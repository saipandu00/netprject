namespace UniProjectHub.Application.Common.Interfaces;

public interface ISimilarityService
{
    Task<IReadOnlyList<SimilarityHit>> FindSimilarAsync(
        string title,
        string @abstract,
        double threshold = 0.65,
        Guid? excludeProjectId = null,
        CancellationToken ct = default);

    Task<string> BuildFingerprintAsync(string title, string @abstract, CancellationToken ct = default);
}

public sealed record SimilarityHit(Guid ProjectId, string Title, double Score);