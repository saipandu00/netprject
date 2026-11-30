using Microsoft.AspNetCore.Identity;
using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Entities;

public class ApplicationUser : IdentityUser<Guid>, IAuditableEntity
{
    public string FullName { get; set; } = default!;
    public string? Bio { get; set; }
    public string? AvatarUrl { get; set; }
    public string? ProfileUrl { get; set; }
    public string? Skills { get; set; }
    public int? AcademicYear { get; set; }
    public string? Department { get; set; }
    public Guid? UniversityId { get; set; }
    public bool IsActive { get; set; } = true;

    public University? University { get; set; }
    public ICollection<ProjectMember> ProjectMemberships { get; set; } = [];
    public ICollection<CollaborationRequest> SentRequests { get; set; } = [];
    public ICollection<CollaborationRequest> ReceivedRequests { get; set; } = [];
    public ICollection<ReviewFeedback> FeedbackGiven { get; set; } = [];
    public ICollection<Bookmark> Bookmarks { get; set; } = [];
    public ICollection<Project> MentoredProjects { get; set; } = [];

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }
}