using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Exceptions;

namespace UniProjectHub.Domain.Entities;

public class ReviewFeedback : BaseEntity, IAuditableEntity
{
    public Guid ProjectId { get; private set; }
    public Guid ReviewerId { get; private set; }
    public Guid? ParentFeedbackId { get; private set; }
    public string Comment { get; private set; } = default!;
    public int? Score { get; private set; }
    public bool IsOfficialReview { get; private set; } = false;
    public bool IsEdited { get; private set; } = false;

    public Project Project { get; private set; } = default!;
    public ApplicationUser Reviewer { get; private set; } = default!;
    public ReviewFeedback? ParentFeedback { get; private set; }
    public ICollection<ReviewFeedback> Replies { get; private set; } = [];

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private ReviewFeedback() { }

    public static ReviewFeedback Create(
        Guid projectId,
        Guid reviewerId,
        string comment,
        Guid? parentFeedbackId = null,
        int? score = null,
        bool isOfficialReview = false)
    {
        if (score is < 0 or > 100)
            throw new DomainException("Score must be between 0 and 100.");

        return new ReviewFeedback
        {
            ProjectId = projectId,
            ReviewerId = reviewerId,
            Comment = comment.Trim(),
            ParentFeedbackId = parentFeedbackId,
            Score = score,
            IsOfficialReview = isOfficialReview
        };
    }

    public void Edit(string newComment)
    {
        Comment = newComment.Trim();
        IsEdited = true;
    }

    public void SetScore(int score)
    {
        if (score is < 0 or > 100)
            throw new DomainException("Score must be between 0 and 100.");
        Score = score;
    }
}