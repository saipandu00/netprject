using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Entities;

public class Bookmark : BaseEntity, IAuditableEntity
{
    public Guid UserId { get; private set; }
    public Guid ProjectId { get; private set; }

    public ApplicationUser User { get; private set; } = default!;
    public Project Project { get; private set; } = default!;

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private Bookmark() { }

    public static Bookmark Create(Guid userId, Guid projectId)
        => new() { UserId = userId, ProjectId = projectId };
}