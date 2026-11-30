using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Domain.Entities;

public class ProjectMilestone : BaseEntity, IAuditableEntity
{
    public Guid ProjectId { get; private set; }
    public string Title { get; private set; } = default!;
    public string? Description { get; private set; }
    public MilestoneStatus Status { get; private set; } = MilestoneStatus.NotStarted;
    public DateOnly DueDate { get; private set; }
    public DateTimeOffset? CompletedAt { get; private set; }

    public Project Project { get; private set; } = default!;

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private ProjectMilestone() { }

    public static ProjectMilestone Create(Guid projectId, string title, string? description, DateOnly dueDate)
        => new()
        {
            ProjectId = projectId,
            Title = title.Trim(),
            Description = description,
            DueDate = dueDate
        };

    public void MarkComplete()
    {
        Status = MilestoneStatus.Completed;
        CompletedAt = DateTimeOffset.UtcNow;
    }

    public void MarkOverdue()
    {
        if (Status == MilestoneStatus.NotStarted || Status == MilestoneStatus.InProgress)
            Status = MilestoneStatus.Overdue;
    }

    public void Start() => Status = MilestoneStatus.InProgress;
}