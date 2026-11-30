using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Domain.Entities;

public class ProjectMember : BaseEntity, IAuditableEntity
{
    public Guid ProjectId { get; private set; }
    public Guid UserId { get; private set; }
    public MemberRole Role { get; private set; } = MemberRole.Contributor;
    public string? Responsibility { get; private set; }
    public DateTimeOffset JoinedAt { get; private set; } = DateTimeOffset.UtcNow;
    public bool IsActive { get; private set; } = true;

    public Project Project { get; private set; } = default!;
    public ApplicationUser User { get; private set; } = default!;

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private ProjectMember() { }

    public static ProjectMember Create(Guid projectId, Guid userId, MemberRole role, string? responsibility = null)
        => new()
        {
            ProjectId = projectId,
            UserId = userId,
            Role = role,
            Responsibility = responsibility
        };

    public void Remove() => IsActive = false;
    public void ChangeRole(MemberRole newRole) => Role = newRole;
}