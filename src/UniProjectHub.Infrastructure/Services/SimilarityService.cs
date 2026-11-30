using System.Text.Json;
using System.Text.RegularExpressions;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Interfaces;

namespace UniProjectHub.Infrastructure.Services;

public sealed class SimilarityService : ISimilarityService
{
    private readonly IApplicationDbContext _db;

    private static readonly HashSet<string> StopWords = new(StringComparer.OrdinalIgnoreCase)
    {
        "a","an","the","and","or","but","in","on","at","to","for","of","with","is","are","was","were",
        "be","been","being","have","has","had","do","does","did","will","would","could","should","may",
        "might","this","that","these","those","i","we","you","he","she","it","they","our","their","its",
        "by","from","about","into","project","system","using","based","use","implementation","development"
    };

    public SimilarityService(IApplicationDbContext db) => _db = db;

    public async Task<IReadOnlyList<SimilarityHit>> FindSimilarAsync(
        string title,
        string @abstract,
        double threshold = 0.65,
        Guid? excludeProjectId = null,
        CancellationToken ct = default)
    {
        var candidateTokens = Tokenise($"{title} {@abstract}");
        var candidateTf = ComputeTf(candidateTokens);

        var existing = await _db.Projects.AsNoTracking()
            .Where(p => p.KeywordFingerprint != null && (excludeProjectId == null || p.Id != excludeProjectId))
            .Select(p => new { p.Id, p.Title, p.KeywordFingerprint })
            .ToListAsync(ct);

        if (existing.Count == 0) return [];

        var allDocTokenSets = existing
            .Select(fp => DeserialiseFingerprint(fp.KeywordFingerprint!).Keys.ToHashSet())
            .Append(candidateTf.Keys.ToHashSet())
            .ToList();

        int n = allDocTokenSets.Count;
        var idf = ComputeIdf(allDocTokenSets, n);
        var candidateVec = BuildTfIdfVector(candidateTf, idf);
        var hits = new List<SimilarityHit>();

        foreach (var ex in existing)
        {
            var exTf = DeserialiseFingerprint(ex.KeywordFingerprint!);
            var exVec = BuildTfIdfVector(exTf, idf);
            var score = CosineSimilarity(candidateVec, exVec);

            if (score >= threshold)
                hits.Add(new SimilarityHit(ex.Id, ex.Title, Math.Round(score, 4)));
        }

        return hits.OrderByDescending(h => h.Score).ToList();
    }

    public Task<string> BuildFingerprintAsync(string title, string @abstract, CancellationToken ct = default)
    {
        var tokens = Tokenise($"{title} {@abstract}");
        var tf = ComputeTf(tokens);
        return Task.FromResult(JsonSerializer.Serialize(tf));
    }

    private static List<string> Tokenise(string text)
        => Regex.Replace(text.ToLowerInvariant(), @"[^a-z\s]", " ")
            .Split(' ', StringSplitOptions.RemoveEmptyEntries)
            .Where(t => t.Length >= 3 && !StopWords.Contains(t))
            .ToList();

    private static Dictionary<string, double> ComputeTf(List<string> tokens)
    {
        if (tokens.Count == 0) return [];
        var freq = new Dictionary<string, int>(StringComparer.Ordinal);
        foreach (var t in tokens) freq[t] = freq.GetValueOrDefault(t) + 1;
        return freq.ToDictionary(kv => kv.Key, kv => (double)kv.Value / tokens.Count, StringComparer.Ordinal);
    }

    private static Dictionary<string, double> ComputeIdf(List<HashSet<string>> docTokenSets, int n)
    {
        var df = new Dictionary<string, int>(StringComparer.Ordinal);
        foreach (var ds in docTokenSets)
            foreach (var term in ds)
                df[term] = df.GetValueOrDefault(term) + 1;

        return df.ToDictionary(kv => kv.Key, kv => Math.Log((n + 1.0) / (kv.Value + 1.0)) + 1.0, StringComparer.Ordinal);
    }

    private static Dictionary<string, double> BuildTfIdfVector(Dictionary<string, double> tf, Dictionary<string, double> idf)
        => tf.ToDictionary(kv => kv.Key, kv => kv.Value * idf.GetValueOrDefault(kv.Key, 1.0), StringComparer.Ordinal);

    private static double CosineSimilarity(Dictionary<string, double> a, Dictionary<string, double> b)
    {
        var dot = a.Sum(kv => kv.Value * b.GetValueOrDefault(kv.Key, 0.0));
        var magA = Math.Sqrt(a.Values.Sum(v => v * v));
        var magB = Math.Sqrt(b.Values.Sum(v => v * v));
        if (magA == 0 || magB == 0) return 0;
        return dot / (magA * magB);
    }

    private static Dictionary<string, double> DeserialiseFingerprint(string json)
        => JsonSerializer.Deserialize<Dictionary<string, double>>(json) ?? [];
}