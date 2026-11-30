using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Enums;
using UniProjectHub.Domain.Events;
using UniProjectHub.Domain.Exceptions;

namespace UniProjectHub.Domain.Entities;

public class Project : BaseEntity, IAuditableEntity
{
    public string Title { get; private set; } = default!;
    public string Abstract { get; private set; } = default!;
    public string? Description { get; private set; }
    public string? TechStack { get; private set; }
    public int AcademicYear { get; private set; }
    public ProjectStatus Status { get; private set; } = ProjectStatus.Draft;
    public ProjectDomain Domain { get; private set; } = ProjectDomain.General;
    public string? RepositoryUrl { get; private set; }
    public string? LiveDemoUrl { get; private set; }
    public string? DocumentationUrl { get; private set; }
    public string? KeywordFingerprint { get; private set; }
    public bool IsPublic { get; private set; } = true;
    public int BookmarkCount { get; private set; } = 0;

    public Guid UniversityId { get; private set; }
    public Guid? MentorId { get; private set; }

    public University University { get; private set; } = default!;
    public ApplicationUser? Mentor { get; private set; }
    public ICollection<ProjectMember> Members { get; private set; } = [];
    public ICollection<ProjectMilestone> Milestones { get; private set; } = [];
    public ICollection<OpenRole> OpenRoles { get; private set; } = [];
    public ICollection<ReviewFeedback> Feedbacks { get; private set; } = [];
    public ICollection<Bookmark> Bookmarks { get; private set; } = [];

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private Project() { }

    public static Project Create(
        string title,
        string @abstract,
        int academicYear,
        ProjectDomain domain,
        Guid universityId,
        bool isPublic = true)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(title);
        ArgumentException.ThrowIfNullOrWhiteSpace(@abstract);

        var project = new Project
        {
            Title = title.Trim(),
            Abstract = @abstract.Trim(),
            AcademicYear = academicYear,
            Domain = domain,
            UniversityId = universityId,
            IsPublic = isPublic,
            Status = ProjectStatus.Draft
        };

        project.AddDomainEvent(new ProjectCreatedEvent(project.Id));
        return project;
    }

    public void UpdateDetails(
        string title,
        string @abstract,
        string? description,
        string? techStack,
        ProjectDomain domain,
        string? repositoryUrl,
        string? liveDemoUrl,
        string? documentationUrl,
        bool isPublic)
    {
        Title = title.Trim();
        Abstract = @abstract.Trim();
        Description = description;
        TechStack = techStack;
        Domain = domain;
        RepositoryUrl = repositoryUrl;
        LiveDemoUrl = liveDemoUrl;
        DocumentationUrl = documentationUrl;
        IsPublic = isPublic;
    }

    public void SubmitForReview()
    {
        if (Status != ProjectStatus.Draft)
            throw new DomainException($"Only Draft projects can be submitted. Current status: {Status}");
        Status = ProjectStatus.UnderReview;
        AddDomainEvent(new ProjectSubmittedEvent(Id));
    }

    public void Approve()
    {
        if (Status != ProjectStatus.UnderReview)
            throw new DomainException("Project must be UnderReview to be approved.");
        Status = ProjectStatus.InProgress;
    }

    public void Reject(string reason)
    {
        if (Status != ProjectStatus.UnderReview)
            throw new DomainException("Project must be UnderReview to be rejected.");
        Status = ProjectStatus.Rejected;
        AddDomainEvent(new ProjectRejectedEvent(Id, reason));
    }

    public void Complete()
    {
        if (Status != ProjectStatus.InProgress)
            throw new DomainException("Project must be InProgress to be completed.");
        Status = ProjectStatus.Completed;
    }

    public void Archive() => Status = ProjectStatus.Archived;
    public void AssignMentor(Guid mentorId) => MentorId = mentorId;
    public void SetKeywordFingerprint(string fingerprintJson) => KeywordFingerprint = fingerprintJson;
    public void IncrementBookmark() => BookmarkCount++;
    public void DecrementBookmark() => BookmarkCount = Math.Max(0, BookmarkCount - 1);
}