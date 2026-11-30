using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Entities;

public class OpenRole : BaseEntity, IAuditableEntity
{
    public Guid ProjectId { get; private set; }
    public string RoleTitle { get; private set; } = default!;
    public string? Description { get; private set; }
    public string? RequiredSkills { get; private set; }
    public bool IsFilled { get; private set; } = false;
    public bool IsOpenToAll { get; private set; } = true;

    public Project Project { get; private set; } = default!;
    public ICollection<CollaborationRequest> Requests { get; private set; } = [];

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private OpenRole() { }

    public static OpenRole Create(Guid projectId, string roleTitle, string? description, string? requiredSkills)
        => new()
        {
            ProjectId = projectId,
            RoleTitle = roleTitle.Trim(),
            Description = description,
            RequiredSkills = requiredSkills
        };

    public void Fill() => IsFilled = true;
}