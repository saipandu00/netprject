namespace UniProjectHub.Domain.Exceptions;

public class DuplicateProjectException : DomainException
{
    public string SimilarProjectTitle { get; }
    public double SimilarityScore { get; }

    public DuplicateProjectException(string similarTitle, double score)
        : base($"Project is too similar to '{similarTitle}' (score: {score:P0}). Please differentiate your idea.")
    {
        SimilarProjectTitle = similarTitle;
        SimilarityScore = score;
    }
}