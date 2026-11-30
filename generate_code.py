import os

ROOT = r"c:\Users\vamsh\OneDrive\Desktop\netprject\src"

files = {}

# ==========================================
# DOMAIN LAYER
# ==========================================

files[r"UniProjectHub.Domain\Common\BaseEntity.cs"] = """namespace UniProjectHub.Domain.Common;

public abstract class BaseEntity
{
    public Guid Id { get; protected set; } = Guid.NewGuid();
    private readonly List<IDomainEvent> _domainEvents = [];
    public IReadOnlyCollection<IDomainEvent> DomainEvents => _domainEvents.AsReadOnly();
    protected void AddDomainEvent(IDomainEvent domainEvent) => _dvomainEvents.Add(domainEvent);
    public void ClearDomainEvents() => _domainEvents.Clear();
}
"""

files[r"UniProjectHub.Domain\Common\IAuditableEntity.cs"] = """namespace UniProjectHub.Domain.Common;

public interface IAuditableEntity
{
    DateTimeOffset CreatedAt { get; set; }
    string? CreatedBy { get; set; }
    DateTimeOffset? LastModifiedAt { get; set; }
    string? LastModifiedBy { get; set; }
}
"""

files[r"UniProjectHub.Domain\Common\IDomainEvent.cs"] = """using MediatR;

namespace UniProjectHub.Domain.Common;

public interface IDomainEvent : INotification { }
"""

files[r"UniProjectHub.Domain\Enums\ProjectStatus.cs"] = """namespace UniProjectHub.Domain.Enums;

public enum ProjectStatus
{
    Draft = 0,
    UnderReview = 1,
    InProgress = 2,
    Completed = 3,
    Archived = 4,
    Rejected = 5
}
"""

files[r"UniProjectHub.Domain\Enums\ProjectDomain.cs"] = """namespace UniProjectHub.Domain.Enums;

public enum ProjectDomain
{
    General = 0,
    ArtificialIntelligence = 1,
    MachineLearning = 2,
    IoT = 3,
    FinTech = 4,
    HealthTech = 5,
    EdTech = 6,
    Cybersecurity = 7,
    WebDevelopment = 8,
    MobileApps = 9,
    CloudComputing = 10,
    Blockchain = 11,
    GameDevelopment = 12,
    DataScience = 13,
    Robotics = 14
}
"""

files[r"UniProjectHub.Domain\Enums\CollaborationStatus.cs"] = """namespace UniProjectHub.Domain.Enums;

public enum CollaborationStatus
{
    Pending = 0,
    Accepted = 1,
    Rejected = 2,
    Withdrawn = 3
}
"""

files[r"UniProjectHub.Domain\Enums\MilestoneStatus.cs"] = """namespace UniProjectHub.Domain.Enums;

public enum MilestoneStatus
{
    NotStarted = 0,
    InProgress = 1,
    Completed = 2,
    Overdue = 3
}
"""

files[r"UniProjectHub.Domain\Enums\MemberRole.cs"] = """namespace UniProjectHub.Domain.Enums;

public enum MemberRole
{
    Owner = 0,
    Contributor = 1,
    Viewer = 2
}
"""

files[r"UniProjectHub.Domain\Exceptions\DomainException.cs"] = """namespace UniProjectHub.Domain.Exceptions;

public class DomainException : Exception
{
    public DomainException(string message) : base(message) { }
    public DomainException(string message, Exception inner) : base(message, inner) { }
}
"""

files[r"UniProjectHub.Domain\Exceptions\DuplicateProjectException.cs"] = """namespace UniProjectHub.Domain.Exceptions;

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
"""

files[r"UniProjectHub.Domain\Events\DomainEvents.cs"] = """using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Events;

public sealed record ProjectCreatedEvent(Guid ProjectId) : IDomainEvent;
public sealed record ProjectSubmittedEvent(Guid ProjectId) : IDomainEvent;
public sealed record ProjectRejectedEvent(Guid ProjectId, string Reason) : IDomainEvent;
public sealed record CollaborationAcceptedEvent(Guid RequestId, Guid ProjectId, Guid ApplicantId) : IDomainEvent;
"""

files[r"UniProjectHub.Domain\Entities\University.cs"] = """using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Entities;

public class University : BaseEntity, IAuditableEntity
{
    public string Name { get; private set; } = default!;
    public string EmailDomain { get; private set; } = default!;
    public string ShortCode { get; private set; } = default!;
    public string City { get; private set; } = default!;
    public string CountryCode { get; private set; } = "IN";
    public string? LogoUrl { get; private set; }
    public string? WebsiteUrl { get; private set; }
    public bool IsVerified { get; private set; } = false;
    public bool IsActive { get; private set; } = true;

    public ICollection<ApplicationUser> Members { get; private set; } = [];
    public ICollection<Project> Projects { get; private set; } = [];

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private University() { }

    public static University Create(
        string name,
        string emailDomain,
        string shortCode,
        string city,
        string countryCode = "IN",
        string? logoUrl = null,
        string? websiteUrl = null)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(name);
        ArgumentException.ThrowIfNullOrWhiteSpace(emailDomain);
        ArgumentException.ThrowIfNullOrWhiteSpace(shortCode);

        return new University
        {
            Name = name.Trim(),
            EmailDomain = emailDomain.Trim().ToLowerInvariant(),
            ShortCode = shortCode.Trim().ToUpperInvariant(),
            City = city.Trim(),
            CountryCode = countryCode.Trim().ToUpperInvariant(),
            LogoUrl = logoUrl,
            WebsiteUrl = websiteUrl
        };
    }

    public void Verify() => IsVerified = true;
    public void Deactivate() => IsActive = false;

    public void Update(string name, string city, string? logoUrl, string? websiteUrl)
    {
        Name = name.Trim();
        City = city.Trim();
        LogoUrl = logoUrl;
        WebsiteUrl = websiteUrl;
    }
}
"""

files[r"UniProjectHub.Domain\Entities\ApplicationUser.cs"] = """using Microsoft.AspNetCore.Identity;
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
"""

files[r"UniProjectHub.Domain\Entities\Project.cs"] = """using UniProjectHub.Domain.Common;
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
"""

files[r"UniProjectHub.Domain\Entities\ProjectMember.cs"] = """using UniProjectHub.Domain.Common;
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
"""

files[r"UniProjectHub.Domain\Entities\ProjectMilestone.cs"] = """using UniProjectHub.Domain.Common;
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
"""

files[r"UniProjectHub.Domain\Entities\OpenRole.cs"] = """using UniProjectHub.Domain.Common;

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
"""

files[r"UniProjectHub.Domain\Entities\CollaborationRequest.cs"] = """using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Enums;
using UniProjectHub.Domain.Events;
using UniProjectHub.Domain.Exceptions;

namespace UniProjectHub.Domain.Entities;

public class CollaborationRequest : BaseEntity, IAuditableEntity
{
    public Guid ProjectId { get; private set; }
    public Guid OpenRoleId { get; private set; }
    public Guid ApplicantId { get; private set; }
    public Guid ReviewedById { get; private set; }
    public string? Message { get; private set; }
    public CollaborationStatus Status { get; private set; } = CollaborationStatus.Pending;
    public string? ReviewerNote { get; private set; }
    public DateTimeOffset? ReviewedAt { get; private set; }

    public Project Project { get; private set; } = default!;
    public OpenRole OpenRole { get; private set; } = default!;
    public ApplicationUser Applicant { get; private set; } = default!;
    public ApplicationUser ReviewedBy { get; private set; } = default!;

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private CollaborationRequest() { }

    public static CollaborationRequest Create(
        Guid projectId,
        Guid openRoleId,
        Guid applicantId,
        Guid reviewedById,
        string? message = null)
        => new()
        {
            ProjectId = projectId,
            OpenRoleId = openRoleId,
            ApplicantId = applicantId,
            ReviewedById = reviewedById,
            Message = message
        };

    public void Accept(string? note = null)
    {
        Status = CollaborationStatus.Accepted;
        ReviewerNote = note;
        ReviewedAt = DateTimeOffset.UtcNow;
        AddDomainEvent(new CollaborationAcceptedEvent(Id, ProjectId, ApplicantId));
    }

    public void Reject(string? note = null)
    {
        Status = CollaborationStatus.Rejected;
        ReviewerNote = note;
        ReviewedAt = DateTimeOffset.UtcNow;
    }

    public void Withdraw()
    {
        if (Status != CollaborationStatus.Pending)
            throw new DomainException("Can only withdraw a pending request.");
        Status = CollaborationStatus.Withdrawn;
    }
}
"""

files[r"UniProjectHub.Domain\Entities\ReviewFeedback.cs"] = """using UniProjectHub.Domain.Common;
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
"""

files[r"UniProjectHub.Domain\Entities\Bookmark.cs"] = """using UniProjectHub.Domain.Common;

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
"""

# ==========================================
# APPLICATION LAYER
# ==========================================

files[r"UniProjectHub.Application\Common\Interfaces\IApplicationDbContext.cs"] = """using Microsoft.EntityFrameworkCore;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IApplicationDbContext
{
    DbSet<University> Universities { get; }
    DbSet<ApplicationUser> Users { get; }
    DbSet<Project> Projects { get; }
    DbSet<ProjectMember> ProjectMembers { get; }
    DbSet<ProjectMilestone> ProjectMilestones { get; }
    DbSet<CollaborationRequest> CollaborationRequests { get; }
    DbSet<ReviewFeedback> ReviewFeedbacks { get; }
    DbSet<OpenRole> OpenRoles { get; }
    DbSet<Bookmark> Bookmarks { get; }

    Task<int> SaveChangesAsync(CancellationToken cancellationToken = default);
}
"""

files[r"UniProjectHub.Application\Common\Interfaces\IRepository.cs"] = """using System.Linq.Expressions;
using UniProjectHub.Domain.Common;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IRepository<T> where T : BaseEntity
{
    Task<T?> GetByIdAsync(Guid id, CancellationToken ct = default);
    Task<IEnumerable<T>> GetAllAsync(CancellationToken ct = default);
    Task<IEnumerable<T>> FindAsync(Expression<Func<T, bool>> predicate, CancellationToken ct = default);
    Task<T?> FirstOrDefaultAsync(Expression<Func<T, bool>> predicate, CancellationToken ct = default);
    Task<bool> AnyAsync(Expression<Func<T, bool>> predicate, CancellationToken ct = default);
    Task<int> CountAsync(Expression<Func<T, bool>>? predicate = null, CancellationToken ct = default);
    Task AddAsync(T entity, CancellationToken ct = default);
    void Update(T entity);
    void Remove(T entity);
    IQueryable<T> Query();
}
"""

files[r"UniProjectHub.Application\Common\Interfaces\IUnitOfWork.cs"] = """using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IUnitOfWork : IAsyncDisposable
{
    IRepository<University> Universities { get; }
    IRepository<Project> Projects { get; }
    IRepository<ProjectMember> ProjectMembers { get; }
    IRepository<ProjectMilestone> ProjectMilestones { get; }
    IRepository<CollaborationRequest> CollaborationRequests { get; }
    IRepository<ReviewFeedback> ReviewFeedbacks { get; }
    IRepository<OpenRole> OpenRoles { get; }
    IRepository<Bookmark> Bookmarks { get; }

    Task<int> SaveChangesAsync(CancellationToken ct = default);
    Task BeginTransactionAsync(CancellationToken ct = default);
    Task CommitAsync(CancellationToken ct = default);
    Task RollbackAsync(CancellationToken ct = default);
}
"""

files[r"UniProjectHub.Application\Common\Interfaces\ICurrentUserService.cs"] = """namespace UniProjectHub.Application.Common.Interfaces;

public interface ICurrentUserService
{
    Guid? UserId { get; }
    string? UserName { get; }
    string? Email { get; }
    bool IsAuthenticated { get; }
    bool IsInRole(string role);
}
"""

files[r"UniProjectHub.Application\Common\Interfaces\ISimilarityService.cs"] = """namespace UniProjectHub.Application.Common.Interfaces;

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
"""

files[r"UniProjectHub.Application\Common\Interfaces\IJwtTokenGenerator.cs"] = """using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IJwtTokenGenerator
{
    string GenerateToken(ApplicationUser user, IEnumerable<string> roles);
}
"""

files[r"UniProjectHub.Application\Common\Exceptions\NotFoundException.cs"] = """namespace UniProjectHub.Application.Common.Exceptions;

public class NotFoundException : Exception
{
    public NotFoundException(string name, object key) : base($"Entity '{name}' ({key}) was not found.") { }
}
"""

files[r"UniProjectHub.Application\Common\Exceptions\ForbiddenAccessException.cs"] = """namespace UniProjectHub.Application.Common.Exceptions;

public class ForbiddenAccessException : Exception
{
    public ForbiddenAccessException() : base("You do not have permission to perform this action.") { }
}
"""

files[r"UniProjectHub.Application\Common\Exceptions\ValidationException.cs"] = """using FluentValidation.Results;

namespace UniProjectHub.Application.Common.Exceptions;

public class ValidationException : Exception
{
    public IDictionary<string, string[]> Errors { get; }

    public ValidationException(IEnumerable<ValidationFailure> failures) : base("One or more validation failures occurred.")
    {
        Errors = failures.GroupBy(f => f.PropertyName, f => f.ErrorMessage)
            .ToDictionary(g => g.Key, g => g.ToArray());
    }
}
"""

files[r"UniProjectHub.Application\Common\Models\PaginatedList.cs"] = """using Microsoft.EntityFrameworkCore;

namespace UniProjectHub.Application.Common.Models;

public sealed class PaginatedList<T>
{
    public IReadOnlyList<T> Items { get; }
    public int PageNumber { get; }
    public int TotalPages { get; }
    public int TotalCount { get; }
    public bool HasPrevious => PageNumber > 1;
    public bool HasNext => PageNumber < TotalPages;

    private PaginatedList(IReadOnlyList<T> items, int count, int pageNumber, int pageSize)
    {
        Items = items;
        TotalCount = count;
        PageNumber = pageNumber;
        TotalPages = (int)Math.Ceiling(count / (double)pageSize);
    }

    public static async Task<PaginatedList<T>> CreateAsync(IQueryable<T> source, int pageNumber, int pageSize, CancellationToken ct = default)
    {
        var count = await source.CountAsync(ct);
        var items = await source.Skip((pageNumber - 1) * pageSize).Take(pageSize).ToListAsync(ct);
        return new PaginatedList<T>(items, count, pageNumber, pageSize);
    }
}
"""

files[r"UniProjectHub.Application\Common\Models\Result.cs"] = """namespace UniProjectHub.Application.Common.Models;

public sealed class Result<T>
{
    public bool IsSuccess { get; }
    public T? Value { get; }
    public string? Error { get; }

    private Result(bool success, T? value, string? error)
    {
        IsSuccess = success;
        Value = value;
        Error = error;
    }

    public static Result<T> Success(T value) => new(true, value, null);
    public static Result<T> Failure(string error) => new(false, default, error);

    public TOut Match<TOut>(Func<T, TOut> onSuccess, Func<string, TOut> onFailure)
        => IsSuccess ? onSuccess(Value!) : onFailure(Error!);
}
"""

files[r"UniProjectHub.Application\Common\Behaviours\ValidationBehaviour.cs"] = """using FluentValidation;
using MediatR;
using ValidationException = UniProjectHub.Application.Common.Exceptions.ValidationException;

namespace UniProjectHub.Application.Common.Behaviours;

public sealed class ValidationBehaviour<TRequest, TResponse> : IPipelineBehavior<TRequest, TResponse> where TRequest : notnull
{
    private readonly IEnumerable<IValidator<TRequest>> _validators;

    public ValidationBehaviour(IEnumerable<IValidator<TRequest>> validators) => _validators = validators;

    public async Task<TResponse> Handle(TRequest request, RequestHandlerDelegate<TResponse> next, CancellationToken cancellationToken)
    {
        if (!_validators.Any()) return await next();

        var context = new ValidationContext<TRequest>(request);
        var failures = (await Task.WhenAll(_validators.Select(v => v.ValidateAsync(context, cancellationToken))))
            .SelectMany(r => r.Errors).Where(f => f is not null).ToList();

        if (failures.Count != 0) throw new ValidationException(failures);

        return await next();
    }
}
"""

files[r"UniProjectHub.Application\Common\Behaviours\LoggingBehaviour.cs"] = """using MediatR;
using Microsoft.Extensions.Logging;
using UniProjectHub.Application.Common.Interfaces;

namespace UniProjectHub.Application.Common.Behaviours;

public sealed class LoggingBehaviour<TRequest, TResponse> : IPipelineBehavior<TRequest, TResponse> where TRequest : notnull
{
    private readonly ILogger<LoggingBehaviour<TRequest, TResponse>> _logger;
    private readonly ICurrentUserService _currentUser;

    public LoggingBehaviour(ILogger<LoggingBehaviour<TRequest, TResponse>> logger, ICurrentUserService currentUser)
    {
        _logger = logger;
        _currentUser = currentUser;
    }

    public async Task<TResponse> Handle(TRequest request, RequestHandlerDelegate<TResponse> next, CancellationToken cancellationToken)
    {
        var name = typeof(TRequest).Name;
        var userId = _currentUser.UserId?.ToString() ?? "anonymous";

        _logger.LogInformation("[MediatR] Handling {Request} | User: {UserId}", name, userId);
        var response = await next();
        _logger.LogInformation("[MediatR] Handled  {Request} | User: {UserId}", name, userId);

        return response;
    }
}
"""

files[r"UniProjectHub.Application\DTOs\ProjectDto.cs"] = """namespace UniProjectHub.Application.DTOs;

public sealed record ProjectDto(
    Guid Id,
    string Title,
    string Abstract,
    string? Description,
    string? TechStack,
    int AcademicYear,
    string Status,
    string Domain,
    string? RepositoryUrl,
    string? LiveDemoUrl,
    string? DocumentationUrl,
    bool IsPublic,
    int BookmarkCount,
    Guid UniversityId,
    string UniversityName,
    Guid? MentorId,
    string? MentorName,
    DateTimeOffset CreatedAt,
    IReadOnlyList<ProjectMemberDto> Members,
    IReadOnlyList<ProjectMilestoneDto> Milestones,
    IReadOnlyList<OpenRoleDto> OpenRoles);

public sealed record ProjectSummaryDto(
    Guid Id,
    string Title,
    string Abstract,
    string Status,
    string Domain,
    string UniversityName,
    int AcademicYear,
    int BookmarkCount,
    bool IsPublic,
    DateTimeOffset CreatedAt);

public sealed record ProjectMemberDto(Guid UserId, string FullName, string Role, string? Responsibility, string? UniversityName);
public sealed record ProjectMilestoneDto(Guid Id, string Title, string? Description, string Status, DateOnly DueDate, DateTimeOffset? CompletedAt);
public sealed record OpenRoleDto(Guid Id, string RoleTitle, string? Description, string? RequiredSkills, bool IsFilled, bool IsOpenToAll);
"""

files[r"UniProjectHub.Application\DTOs\CollaborationDto.cs"] = """namespace UniProjectHub.Application.DTOs;

public sealed record CollaborationRequestDto(
    Guid Id,
    Guid ProjectId,
    string ProjectTitle,
    Guid OpenRoleId,
    string RoleTitle,
    Guid ApplicantId,
    string ApplicantName,
    string ApplicantUniversity,
    string? Message,
    string Status,
    string? ReviewerNote,
    DateTimeOffset? ReviewedAt,
    DateTimeOffset CreatedAt);

public sealed record SimilarityHitDto(Guid ProjectId, string ProjectTitle, double SimilarityScore, string WarningMessage);
"""

files[r"UniProjectHub.Application\DTOs\UserDto.cs"] = """namespace UniProjectHub.Application.DTOs;

public sealed record UserDto(
    Guid Id,
    string FullName,
    string Email,
    string? Bio,
    string? AvatarUrl,
    string? Department,
    string? Skills,
    int? AcademicYear,
    Guid? UniversityId,
    string? UniversityName,
    IReadOnlyList<string> Roles);
"""

files[r"UniProjectHub.Application\DTOs\UniversityDto.cs"] = """namespace UniProjectHub.Application.DTOs;

public sealed record UniversityDto(
    Guid Id,
    string Name,
    string EmailDomain,
    string ShortCode,
    string City,
    string CountryCode,
    string? LogoUrl,
    string? WebsiteUrl,
    bool IsVerified);
"""

files[r"UniProjectHub.Application\DTOs\AuthDto.cs"] = """namespace UniProjectHub.Application.DTOs;

public sealed record AuthResult(bool Success, string? Token, string? Error);
"""

files[r"UniProjectHub.Application\Mappings\MappingProfile.cs"] = """using Mapster;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Mappings;

public static class MappingProfile
{
    public static void RegisterMappings(TypeAdapterConfig config)
    {
        config.NewConfig<University, UniversityDto>();

        config.NewConfig<Project, ProjectSummaryDto>()
            .Map(d => d.UniversityName, s => s.University.Name)
            .Map(d => d.Status, s => s.Status.ToString())
            .Map(d => d.Domain, s => s.Domain.ToString());

        config.NewConfig<Project, ProjectDto>()
            .Map(d => d.UniversityName, s => s.University.Name)
            .Map(d => d.MentorName, s => s.Mentor != null ? s.Mentor.FullName : null)
            .Map(d => d.Status, s => s.Status.ToString())
            .Map(d => d.Domain, s => s.Domain.ToString())
            .Map(d => d.Members, s => s.Members.Where(m => m.IsActive)
                .Select(m => new ProjectMemberDto(m.UserId, m.User.FullName, m.Role.ToString(),
                    m.Responsibility, m.User.University != null ? m.User.University.Name : null)).ToList())
            .Map(d => d.Milestones, s => s.Milestones.Adapt<List<ProjectMilestoneDto>>())
            .Map(d => d.OpenRoles, s => s.OpenRoles.Adapt<List<OpenRoleDto>>());

        config.NewConfig<ProjectMilestone, ProjectMilestoneDto>()
            .Map(d => d.Status, s => s.Status.ToString());

        config.NewConfig<OpenRole, OpenRoleDto>();

        config.NewConfig<CollaborationRequest, CollaborationRequestDto>()
            .Map(d => d.ProjectTitle, s => s.Project.Title)
            .Map(d => d.RoleTitle, s => s.OpenRole.RoleTitle)
            .Map(d => d.ApplicantName, s => s.Applicant.FullName)
            .Map(d => d.ApplicantUniversity, s => s.Applicant.University != null ? s.Applicant.University.Name : "Unknown")
            .Map(d => d.Status, s => s.Status.ToString());
    }
}
"""

files[r"UniProjectHub.Application\Features\Auth\Commands\Register\RegisterCommand.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Auth.Commands.Register;

public sealed record RegisterCommand(
    string FullName,
    string Email,
    string Password,
    Guid UniversityId,
    string Role = "Student") : IRequest<AuthResult>;
"""

files[r"UniProjectHub.Application\Features\Auth\Commands\Register\RegisterCommandValidator.cs"] = """using FluentValidation;

namespace UniProjectHub.Application.Features.Auth.Commands.Register;

public sealed class RegisterCommandValidator : AbstractValidator<RegisterCommand>
{
    public RegisterCommandValidator()
    {
        RuleFor(x => x.FullName).NotEmpty().MaximumLength(200);
        RuleFor(x => x.Email).NotEmpty().EmailAddress();
        RuleFor(x => x.Password).NotEmpty().MinimumLength(8)
            .Matches(@"[A-Z]").WithMessage("Password must contain at least one uppercase letter.")
            .Matches(@"[0-9]").WithMessage("Password must contain at least one digit.")
            .Matches(@"[\W_]").WithMessage("Password must contain at least one special character.");
        RuleFor(x => x.UniversityId).NotEmpty();
    }
}
"""

files[r"UniProjectHub.Application\Features\Auth\Commands\Register\RegisterCommandHandler.cs"] = """using MediatR;
using Microsoft.AspNetCore.Identity;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Features.Auth.Commands.Register;

public sealed class RegisterCommandHandler : IRequestHandler<RegisterCommand, AuthResult>
{
    private readonly UserManager<ApplicationUser> _userManager;
    private readonly IUnitOfWork _uow;
    private readonly IJwtTokenGenerator _jwt;

    public RegisterCommandHandler(UserManager<ApplicationUser> userManager, IUnitOfWork uow, IJwtTokenGenerator jwt)
    {
        _userManager = userManager;
        _uow = uow;
        _jwt = jwt;
    }

    public async Task<AuthResult> Handle(RegisterCommand request, CancellationToken ct)
    {
        var university = await _uow.Universities.GetByIdAsync(request.UniversityId, ct)
            ?? throw new NotFoundException(nameof(University), request.UniversityId);

        if (!university.IsVerified) return new AuthResult(false, null, "University is not yet verified.");

        var emailDomain = request.Email.Split('@').LastOrDefault()?.ToLowerInvariant();
        if (emailDomain != university.EmailDomain)
            return new AuthResult(false, null, $"Email domain must be @{university.EmailDomain}");

        var user = new ApplicationUser
        {
            FullName = request.FullName.Trim(),
            Email = request.Email.Trim().ToLowerInvariant(),
            UserName = request.Email.Trim().ToLowerInvariant(),
            UniversityId = request.UniversityId
        };

        var result = await _userManager.CreateAsync(user, request.Password);
        if (!result.Succeeded)
            return new AuthResult(false, null, string.Join("; ", result.Errors.Select(e => e.Description)));

        var allowedRoles = new[] { "Student", "Faculty", "CollegeAdmin" };
        var role = allowedRoles.Contains(request.Role) ? request.Role : "Student";
        await _userManager.AddToRoleAsync(user, role);

        var roles = await _userManager.GetRolesAsync(user);
        var token = _jwt.GenerateToken(user, roles);

        return new AuthResult(true, token, null);
    }
}
"""

files[r"UniProjectHub.Application\Features\Auth\Commands\Login\LoginCommand.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Auth.Commands.Login;

public sealed record LoginCommand(string Email, string Password) : IRequest<AuthResult>;
"""

files[r"UniProjectHub.Application\Features\Auth\Commands\Login\LoginCommandHandler.cs"] = """using MediatR;
using Microsoft.AspNetCore.Identity;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Features.Auth.Commands.Login;

public sealed class LoginCommandHandler : IRequestHandler<LoginCommand, AuthResult>
{
    private readonly UserManager<ApplicationUser> _userManager;
    private readonly SignInManager<ApplicationUser> _signInManager;
    private readonly IJwtTokenGenerator _jwt;

    public LoginCommandHandler(UserManager<ApplicationUser> um, SignInManager<ApplicationUser> sm, IJwtTokenGenerator jwt)
    {
        _userManager = um;
        _signInManager = sm;
        _jwt = jwt;
    }

    public async Task<AuthResult> Handle(LoginCommand request, CancellationToken ct)
    {
        var user = await _userManager.FindByEmailAsync(request.Email);
        if (user is null || !user.IsActive)
            return new AuthResult(false, null, "Invalid email or password.");

        var result = await _signInManager.CheckPasswordSignInAsync(user, request.Password, lockoutOnFailure: true);
        if (!result.Succeeded)
            return new AuthResult(false, null, result.IsLockedOut ? "Account locked." : "Invalid credentials.");

        var roles = await _userManager.GetRolesAsync(user);
        var token = _jwt.GenerateToken(user, roles);

        return new AuthResult(true, token, null);
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\CreateProject\CreateProjectCommand.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.CreateProject;

public sealed record CreateProjectCommand(
    string Title,
    string Abstract,
    string? Description,
    string? TechStack,
    int AcademicYear,
    ProjectDomain Domain,
    string? RepositoryUrl,
    string? LiveDemoUrl,
    bool IsPublic = true) : IRequest<CreateProjectResult>;

public sealed record CreateProjectResult(ProjectDto? Project, IReadOnlyList<SimilarityHitDto> SimilarityWarnings, bool IsDuplicate);
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\CreateProject\CreateProjectCommandValidator.cs"] = """using FluentValidation;

namespace UniProjectHub.Application.Features.Projects.Commands.CreateProject;

public sealed class CreateProjectCommandValidator : AbstractValidator<CreateProjectCommand>
{
    public CreateProjectCommandValidator()
    {
        RuleFor(x => x.Title).NotEmpty().MaximumLength(300);
        RuleFor(x => x.Abstract).NotEmpty().MinimumLength(50).MaximumLength(500);
        RuleFor(x => x.AcademicYear).InclusiveBetween(2000, DateTime.UtcNow.Year + 1);
        RuleFor(x => x.Domain).IsInEnum();
        RuleFor(x => x.RepositoryUrl).Must(url => url is null || Uri.TryCreate(url, UriKind.Absolute, out _)).When(x => x.RepositoryUrl != null);
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\CreateProject\CreateProjectCommandHandler.cs"] = """using Mapster;
using MediatR;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.CreateProject;

public sealed class CreateProjectCommandHandler : IRequestHandler<CreateProjectCommand, CreateProjectResult>
{
    private readonly IUnitOfWork _uow;
    private readonly ISimilarityService _similarity;
    private readonly ICurrentUserService _currentUser;
    private readonly UserManager<ApplicationUser> _userManager;

    public CreateProjectCommandHandler(
        IUnitOfWork uow,
        ISimilarityService similarity,
        ICurrentUserService currentUser,
        UserManager<ApplicationUser> userManager)
    {
        _uow = uow;
        _similarity = similarity;
        _currentUser = currentUser;
        _userManager = userManager;
    }

    public async Task<CreateProjectResult> Handle(CreateProjectCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var user = await _userManager.FindByIdAsync(userId.ToString()) ?? throw new NotFoundException(nameof(ApplicationUser), userId);
        if (user.UniversityId is null) throw new Domain.Exceptions.DomainException("User must be affiliated with a university.");

        var hits = await _similarity.FindSimilarAsync(request.Title, request.Abstract, 0.65, ct: ct);
        var warnings = hits.Select(h => new SimilarityHitDto(h.ProjectId, h.Title, h.Score,
            $"Your project is {h.Score:P0} similar to '{h.Title}'. Please differentiate.")).ToList();

        if (hits.Any(h => h.Score >= 0.90))
            return new CreateProjectResult(null, warnings, true);

        var project = Project.Create(request.Title, request.Abstract, request.AcademicYear, request.Domain, user.UniversityId.Value, request.IsPublic);
        project.UpdateDetails(request.Title, request.Abstract, request.Description, request.TechStack, request.Domain, request.RepositoryUrl, request.LiveDemoUrl, null, request.IsPublic);

        var fingerprint = await _similarity.BuildFingerprintAsync(request.Title, request.Abstract, ct);
        project.SetKeywordFingerprint(fingerprint);

        await _uow.Projects.AddAsync(project, ct);
        await _uow.SaveChangesAsync(ct);

        var ownerMember = ProjectMember.Create(project.Id, userId, MemberRole.Owner, "Project Owner");
        await _uow.ProjectMembers.AddAsync(ownerMember, ct);
        await _uow.SaveChangesAsync(ct);

        var saved = await _uow.Projects.Query()
            .Include(p => p.University).Include(p => p.Members).ThenInclude(m => m.User).ThenInclude(u => u.University)
            .Include(p => p.Milestones).Include(p => p.OpenRoles)
            .FirstOrDefaultAsync(p => p.Id == project.Id, ct);

        return new CreateProjectResult(saved!.Adapt<ProjectDto>(), warnings, false);
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\UpdateProject\UpdateProjectCommand.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.UpdateProject;

public sealed record UpdateProjectCommand(
    Guid ProjectId,
    string Title,
    string Abstract,
    string? Description,
    string? TechStack,
    ProjectDomain Domain,
    string? RepositoryUrl,
    string? LiveDemoUrl,
    string? DocumentationUrl,
    bool IsPublic) : IRequest<ProjectDto>;
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\UpdateProject\UpdateProjectCommandValidator.cs"] = """using FluentValidation;

namespace UniProjectHub.Application.Features.Projects.Commands.UpdateProject;

public sealed class UpdateProjectCommandValidator : AbstractValidator<UpdateProjectCommand>
{
    public UpdateProjectCommandValidator()
    {
        RuleFor(x => x.ProjectId).NotEmpty();
        RuleFor(x => x.Title).NotEmpty().MaximumLength(300);
        RuleFor(x => x.Abstract).NotEmpty().MinimumLength(50).MaximumLength(500);
        RuleFor(x => x.Domain).IsInEnum();
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\UpdateProject\UpdateProjectCommandHandler.cs"] = """using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.UpdateProject;

public sealed class UpdateProjectCommandHandler : IRequestHandler<UpdateProjectCommand, ProjectDto>
{
    private readonly IUnitOfWork _uow;
    private readonly ISimilarityService _similarity;
    private readonly ICurrentUserService _currentUser;

    public UpdateProjectCommandHandler(IUnitOfWork uow, ISimilarityService similarity, ICurrentUserService currentUser)
    {
        _uow = uow;
        _similarity = similarity;
        _currentUser = currentUser;
    }

    public async Task<ProjectDto> Handle(UpdateProjectCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var project = await _uow.Projects.Query().Include(p => p.Members).Include(p => p.University)
            .FirstOrDefaultAsync(p => p.Id == request.ProjectId, ct) ?? throw new NotFoundException(nameof(Project), request.ProjectId);

        bool isOwner = project.Members.Any(m => m.UserId == userId && m.Role == MemberRole.Owner);
        if (!isOwner && !_currentUser.IsInRole("SuperAdmin")) throw new ForbiddenAccessException();

        if (project.Status == ProjectStatus.Archived)
            throw new Domain.Exceptions.DomainException("Archived projects cannot be edited.");

        project.UpdateDetails(request.Title, request.Abstract, request.Description, request.TechStack, request.Domain,
            request.RepositoryUrl, request.LiveDemoUrl, request.DocumentationUrl, request.IsPublic);

        var fp = await _similarity.BuildFingerprintAsync(request.Title, request.Abstract, ct);
        project.SetKeywordFingerprint(fp);

        _uow.Projects.Update(project);
        await _uow.SaveChangesAsync(ct);

        return project.Adapt<ProjectDto>();
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\SubmitForReview\SubmitProjectCommand.cs"] = """using MediatR;

namespace UniProjectHub.Application.Features.Projects.Commands.SubmitForReview;

public sealed record SubmitProjectCommand(Guid ProjectId) : IRequest<bool>;
"""

files[r"UniProjectHub.Application\Features\Projects\Commands\SubmitForReview\SubmitProjectCommandHandler.cs"] = """using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.SubmitForReview;

public sealed class SubmitProjectCommandHandler : IRequestHandler<SubmitProjectCommand, bool>
{
    private readonly IUnitOfWork _uow;
    private readonly ICurrentUserService _currentUser;

    public SubmitProjectCommandHandler(IUnitOfWork uow, ICurrentUserService currentUser)
    {
        _uow = uow;
        _currentUser = currentUser;
    }

    public async Task<bool> Handle(SubmitProjectCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var project = await _uow.Projects.Query().Include(p => p.Members)
            .FirstOrDefaultAsync(p => p.Id == request.ProjectId, ct) ?? throw new NotFoundException(nameof(Project), request.ProjectId);

        if (!project.Members.Any(m => m.UserId == userId && m.Role == MemberRole.Owner))
            throw new ForbiddenAccessException();

        project.SubmitForReview();
        _uow.Projects.Update(project);
        await _uow.SaveChangesAsync(ct);
        return true;
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Queries\GetProjects\GetProjectsQuery.cs"] = """using MediatR;
using UniProjectHub.Application.Common.Models;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjects;

public sealed record GetProjectsQuery(
    int PageNumber = 1,
    int PageSize = 20,
    string? SearchTerm = null,
    Guid? UniversityId = null,
    ProjectDomain? Domain = null,
    ProjectStatus? Status = null,
    int? AcademicYear = null,
    string? TechStack = null,
    bool PublicOnly = true) : IRequest<PaginatedList<ProjectSummaryDto>>;
"""

files[r"UniProjectHub.Application\Features\Projects\Queries\GetProjects\GetProjectsQueryHandler.cs"] = """using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.Common.Models;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjects;

public sealed class GetProjectsQueryHandler : IRequestHandler<GetProjectsQuery, PaginatedList<ProjectSummaryDto>>
{
    private readonly IApplicationDbContext _db;

    public GetProjectsQueryHandler(IApplicationDbContext db) => _db = db;

    public Task<PaginatedList<ProjectSummaryDto>> Handle(GetProjectsQuery request, CancellationToken ct)
    {
        var query = _db.Projects.AsNoTracking().Include(p => p.University).AsQueryable();

        if (request.PublicOnly) query = query.Where(p => p.IsPublic);
        if (request.UniversityId.HasValue) query = query.Where(p => p.UniversityId == request.UniversityId);
        if (request.Domain.HasValue) query = query.Where(p => p.Domain == request.Domain);
        if (request.Status.HasValue) query = query.Where(p => p.Status == request.Status);
        if (request.AcademicYear.HasValue) query = query.Where(p => p.AcademicYear == request.AcademicYear);
        if (!string.IsNullOrWhiteSpace(request.TechStack))
            query = query.Where(p => p.TechStack != null && p.TechStack.Contains(request.TechStack));

        if (!string.IsNullOrWhiteSpace(request.SearchTerm))
        {
            var term = request.SearchTerm.Trim().ToLower();
            query = query.Where(p => EF.Functions.Like(p.Title.ToLower(), $"%{term}%") || EF.Functions.Like(p.Abstract.ToLower(), $"%{term}%"));
        }

        query = query.OrderByDescending(p => p.CreatedAt);

        var projected = query.Select(p => new ProjectSummaryDto(
            p.Id,
            p.Title,
            p.Abstract,
            p.Status.ToString(),
            p.Domain.ToString(),
            p.University.Name,
            p.AcademicYear,
            p.BookmarkCount,
            p.IsPublic,
            p.CreatedAt));

        return PaginatedList<ProjectSummaryDto>.CreateAsync(projected, request.PageNumber, request.PageSize, ct);
    }
}
"""

files[r"UniProjectHub.Application\Features\Projects\Queries\GetProjectById\GetProjectByIdQuery.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjectById;

public sealed record GetProjectByIdQuery(Guid ProjectId) : IRequest<ProjectDto>;
"""

files[r"UniProjectHub.Application\Features\Projects\Queries\GetProjectById\GetProjectByIdQueryHandler.cs"] = """using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjectById;

public sealed class GetProjectByIdQueryHandler : IRequestHandler<GetProjectByIdQuery, ProjectDto>
{
    private readonly IApplicationDbContext _db;

    public GetProjectByIdQueryHandler(IApplicationDbContext db) => _db = db;

    public async Task<ProjectDto> Handle(GetProjectByIdQuery request, CancellationToken ct)
    {
        var project = await _db.Projects.AsNoTracking()
            .Include(p => p.University).Include(p => p.Mentor)
            .Include(p => p.Members.Where(m => m.IsActive)).ThenInclude(m => m.User).ThenInclude(u => u.University)
            .Include(p => p.Milestones).Include(p => p.OpenRoles)
            .AsSplitQuery().FirstOrDefaultAsync(p => p.Id == request.ProjectId, ct)
            ?? throw new NotFoundException(nameof(Project), request.ProjectId);

        return project.Adapt<ProjectDto>();
    }
}
"""

files[r"UniProjectHub.Application\Features\Collaboration\Commands\SendCollaborationRequest\SendCollaborationRequestCommand.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

public sealed record SendCollaborationRequestCommand(Guid ProjectId, Guid OpenRoleId, string? Message) : IRequest<CollaborationRequestDto>;
"""

files[r"UniProjectHub.Application\Features\Collaboration\Commands\SendCollaborationRequest\SendCollaborationRequestValidator.cs"] = """using FluentValidation;

namespace UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

public sealed class SendCollaborationRequestValidator : AbstractValidator<SendCollaborationRequestCommand>
{
    public SendCollaborationRequestValidator()
    {
        RuleFor(x => x.ProjectId).NotEmpty();
        RuleFor(x => x.OpenRoleId).NotEmpty();
        RuleFor(x => x.Message).MaximumLength(2000).When(x => x.Message is not null);
    }
}
"""

files[r"UniProjectHub.Application\Features\Collaboration\Commands\SendCollaborationRequest\SendCollaborationRequestHandler.cs"] = """using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

public sealed class SendCollaborationRequestHandler : IRequestHandler<SendCollaborationRequestCommand, CollaborationRequestDto>
{
    private readonly IUnitOfWork _uow;
    private readonly ICurrentUserService _currentUser;

    public SendCollaborationRequestHandler(IUnitOfWork uow, ICurrentUserService currentUser)
    {
        _uow = uow;
        _currentUser = currentUser;
    }

    public async Task<CollaborationRequestDto> Handle(SendCollaborationRequestCommand request, CancellationToken ct)
    {
        var applicantId = _currentUser.UserId ?? throw new ForbiddenAccessException();

        var openRole = await _uow.OpenRoles.Query()
            .Include(r => r.Project).ThenInclude(p => p.Members)
            .FirstOrDefaultAsync(r => r.Id == request.OpenRoleId && r.ProjectId == request.ProjectId, ct)
            ?? throw new NotFoundException(nameof(OpenRole), request.OpenRoleId);

        if (openRole.IsFilled) throw new Domain.Exceptions.DomainException("This role has already been filled.");
        if (openRole.Project.Members.Any(m => m.UserId == applicantId && m.IsActive))
            throw new Domain.Exceptions.DomainException("You are already a member of this project.");

        bool dup = await _uow.CollaborationRequests.AnyAsync(
            r => r.OpenRoleId == request.OpenRoleId && r.ApplicantId == applicantId && r.Status == CollaborationStatus.Pending, ct);
        if (dup) throw new Domain.Exceptions.DomainException("You already have a pending request for this role.");

        var owner = openRole.Project.Members.FirstOrDefault(m => m.Role == MemberRole.Owner)
            ?? throw new Domain.Exceptions.DomainException("Project has no owner.");

        var collab = CollaborationRequest.Create(request.ProjectId, request.OpenRoleId, applicantId, owner.UserId, request.Message);
        await _uow.CollaborationRequests.AddAsync(collab, ct);
        await _uow.SaveChangesAsync(ct);

        var saved = await _uow.CollaborationRequests.Query()
            .Include(r => r.Project).Include(r => r.OpenRole).Include(r => r.Applicant).ThenInclude(u => u.University)
            .FirstAsync(r => r.Id == collab.Id, ct);

        return saved.Adapt<CollaborationRequestDto>();
    }
}
"""

files[r"UniProjectHub.Application\Features\Collaboration\Commands\RespondToRequest\RespondToRequestCommand.cs"] = """using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Collaboration.Commands.RespondToRequest;

public sealed record RespondToRequestCommand(Guid RequestId, bool Accept, string? Note) : IRequest<CollaborationRequestDto>;
"""

files[r"UniProjectHub.Application\Features\Collaboration\Commands\RespondToRequest\RespondToRequestHandler.cs"] = """using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Collaboration.Commands.RespondToRequest;

public sealed class RespondToRequestHandler : IRequestHandler<RespondToRequestCommand, CollaborationRequestDto>
{
    private readonly IUnitOfWork _uow;
    private readonly ICurrentUserService _currentUser;

    public RespondToRequestHandler(IUnitOfWork uow, ICurrentUserService currentUser)
    {
        _uow = uow;
        _currentUser = currentUser;
    }

    public async Task<CollaborationRequestDto> Handle(RespondToRequestCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var collab = await _uow.CollaborationRequests.Query()
            .Include(r => r.Project).ThenInclude(p => p.Members)
            .Include(r => r.OpenRole).Include(r => r.Applicant).ThenInclude(u => u.University)
            .FirstOrDefaultAsync(r => r.Id == request.RequestId, ct)
            ?? throw new NotFoundException(nameof(CollaborationRequest), request.RequestId);

        if (collab.ReviewedById != userId && !_currentUser.IsInRole("SuperAdmin"))
            throw new ForbiddenAccessException();

        if (request.Accept)
        {
            collab.Accept(request.Note);
            var newMember = ProjectMember.Create(collab.ProjectId, collab.ApplicantId, MemberRole.Contributor, collab.OpenRole.RoleTitle);
            await _uow.ProjectMembers.AddAsync(newMember, ct);
            collab.OpenRole.Fill();
            _uow.OpenRoles.Update(collab.OpenRole);
        }
        else
        {
            collab.Reject(request.Note);
        }

        _uow.CollaborationRequests.Update(collab);
        await _uow.SaveChangesAsync(ct);

        return collab.Adapt<CollaborationRequestDto>();
    }
}
"""

# ==========================================
# INFRASTRUCTURE LAYER
# ==========================================

files[r"UniProjectHub.Infrastructure\Persistence\AppDbContext.cs"] = """using System.Reflection;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Identity.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence;

public sealed class AppDbContext : IdentityDbContext<ApplicationUser, IdentityRole<Guid>, Guid>, IApplicationDbContext
{
    private readonly ICurrentUserService _currentUserService;

    public AppDbContext(DbContextOptions<AppDbContext> options, ICurrentUserService currentUserService)
        : base(options)
    {
        _currentUserService = currentUserService;
    }

    public DbSet<University> Universities => Set<University>();
    public DbSet<Project> Projects => Set<Project>();
    public DbSet<ProjectMember> ProjectMembers => Set<ProjectMember>();
    public DbSet<ProjectMilestone> ProjectMilestones => Set<ProjectMilestone>();
    public DbSet<CollaborationRequest> CollaborationRequests => Set<CollaborationRequest>();
    public DbSet<ReviewFeedback> ReviewFeedbacks => Set<ReviewFeedback>();
    public DbSet<OpenRole> OpenRoles => Set<OpenRole>();
    public DbSet<Bookmark> Bookmarks => Set<Bookmark>();
    DbSet<ApplicationUser> IApplicationDbContext.Users => Set<ApplicationUser>();

    protected override void OnModelCreating(ModelBuilder builder)
    {
        base.OnModelCreating(builder);
        builder.ApplyConfigurationsFromAssembly(Assembly.GetExecutingAssembly());

        builder.Entity<ApplicationUser>().ToTable("Users");
        builder.Entity<IdentityRole<Guid>>().ToTable("Roles");
        builder.Entity<IdentityUserRole<Guid>>().ToTable("UserRoles");
        builder.Entity<IdentityUserClaim<Guid>>().ToTable("UserClaims");
        builder.Entity<IdentityUserLogin<Guid>>().ToTable("UserLogins");
        builder.Entity<IdentityUserToken<Guid>>().ToTable("UserTokens");
        builder.Entity<IdentityRoleClaim<Guid>>().ToTable("RoleClaims");
    }

    public override async Task<int> SaveChangesAsync(CancellationToken cancellationToken = default)
    {
        var now = DateTimeOffset.UtcNow;
        var userId = _currentUserService.UserId?.ToString();

        foreach (var entry in ChangeTracker.Entries<IAuditableEntity>())
        {
            if (entry.State == EntityState.Added)
            {
                entry.Entity.CreatedAt = now;
                entry.Entity.CreatedBy = userId;
            }
            if (entry.State == EntityState.Modified)
            {
                entry.Entity.LastModifiedAt = now;
                entry.Entity.LastModifiedBy = userId;
            }
        }

        var result = await base.SaveChangesAsync(cancellationToken);

        foreach (var entity in ChangeTracker.Entries<BaseEntity>().Select(e => e.Entity))
            entity.ClearDomainEvents();

        return result;
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\UniversityConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class UniversityConfiguration : IEntityTypeConfiguration<University>
{
    public void Configure(EntityTypeBuilder<University> b)
    {
        b.ToTable("Universities");
        b.HasKey(u => u.Id);
        b.Property(u => u.Name).IsRequired().HasMaxLength(200);
        b.Property(u => u.EmailDomain).IsRequired().HasMaxLength(100);
        b.Property(u => u.ShortCode).IsRequired().HasMaxLength(20);
        b.Property(u => u.City).IsRequired().HasMaxLength(100);
        b.Property(u => u.CountryCode).IsRequired().HasMaxLength(2).HasDefaultValue("IN");
        b.Property(u => u.LogoUrl).HasMaxLength(500);
        b.Property(u => u.WebsiteUrl).HasMaxLength(500);
        b.Property(u => u.IsVerified).HasDefaultValue(false);
        b.Property(u => u.IsActive).HasDefaultValue(true);
        b.Property(u => u.CreatedAt).IsRequired();
        b.Property(u => u.CreatedBy).HasMaxLength(450);
        b.Property(u => u.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(u => u.EmailDomain).IsUnique().HasDatabaseName("IX_Universities_EmailDomain");
        b.HasIndex(u => u.ShortCode).IsUnique().HasDatabaseName("IX_Universities_ShortCode");
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\ApplicationUserConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ApplicationUserConfiguration : IEntityTypeConfiguration<ApplicationUser>
{
    public void Configure(EntityTypeBuilder<ApplicationUser> b)
    {
        b.Property(u => u.FullName).IsRequired().HasMaxLength(200);
        b.Property(u => u.Bio).HasMaxLength(1000);
        b.Property(u => u.AvatarUrl).HasMaxLength(500);
        b.Property(u => u.ProfileUrl).HasMaxLength(500);
        b.Property(u => u.Skills).HasMaxLength(500);
        b.Property(u => u.Department).HasMaxLength(200);
        b.Property(u => u.IsActive).HasDefaultValue(true);
        b.Property(u => u.CreatedAt).IsRequired();
        b.Property(u => u.CreatedBy).HasMaxLength(450);
        b.Property(u => u.LastModifiedBy).HasMaxLength(450);

        b.HasOne(u => u.University).WithMany(u => u.Members).HasForeignKey(u => u.UniversityId).OnDelete(DeleteBehavior.SetNull);
        b.HasIndex(u => u.UniversityId).HasDatabaseName("IX_Users_UniversityId");
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\ProjectConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ProjectConfiguration : IEntityTypeConfiguration<Project>
{
    public void Configure(EntityTypeBuilder<Project> b)
    {
        b.ToTable("Projects");
        b.HasKey(p => p.Id);
        b.Property(p => p.Title).IsRequired().HasMaxLength(300);
        b.Property(p => p.Abstract).IsRequired().HasMaxLength(500);
        b.Property(p => p.Description).HasMaxLength(10_000);
        b.Property(p => p.TechStack).HasMaxLength(500);
        b.Property(p => p.RepositoryUrl).HasMaxLength(500);
        b.Property(p => p.LiveDemoUrl).HasMaxLength(500);
        b.Property(p => p.DocumentationUrl).HasMaxLength(500);
        b.Property(p => p.KeywordFingerprint).HasColumnType("nvarchar(max)");
        b.Property(p => p.Status).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(p => p.Domain).HasConversion<string>().HasMaxLength(50).IsRequired();
        b.Property(p => p.IsPublic).HasDefaultValue(true);
        b.Property(p => p.BookmarkCount).HasDefaultValue(0);
        b.Property(p => p.AcademicYear).IsRequired();
        b.Property(p => p.CreatedAt).IsRequired();
        b.Property(p => p.CreatedBy).HasMaxLength(450);
        b.Property(p => p.LastModifiedBy).HasMaxLength(450);

        b.HasOne(p => p.University).WithMany(u => u.Projects).HasForeignKey(p => p.UniversityId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(p => p.Mentor).WithMany(u => u.MentoredProjects).HasForeignKey(p => p.MentorId).OnDelete(DeleteBehavior.SetNull);

        b.HasIndex(p => new { p.UniversityId, p.Status }).HasDatabaseName("IX_Projects_University_Status");
        b.HasIndex(p => p.Domain).HasDatabaseName("IX_Projects_Domain");
        b.HasIndex(p => p.AcademicYear).HasDatabaseName("IX_Projects_AcademicYear");
        b.HasIndex(p => p.IsPublic).HasDatabaseName("IX_Projects_IsPublic");
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\ProjectMemberConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ProjectMemberConfiguration : IEntityTypeConfiguration<ProjectMember>
{
    public void Configure(EntityTypeBuilder<ProjectMember> b)
    {
        b.ToTable("ProjectMembers");
        b.HasKey(pm => pm.Id);
        b.Property(pm => pm.Role).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(pm => pm.Responsibility).HasMaxLength(200);
        b.Property(pm => pm.IsActive).HasDefaultValue(true);
        b.Property(pm => pm.JoinedAt).IsRequired();
        b.Property(pm => pm.CreatedAt).IsRequired();
        b.Property(pm => pm.CreatedBy).HasMaxLength(450);
        b.Property(pm => pm.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(pm => new { pm.ProjectId, pm.UserId }).IsUnique().HasDatabaseName("IX_ProjectMembers_Project_User");

        b.HasOne(pm => pm.Project).WithMany(p => p.Members).HasForeignKey(pm => pm.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasOne(pm => pm.User).WithMany(u => u.ProjectMemberships).HasForeignKey(pm => pm.UserId).OnDelete(DeleteBehavior.Restrict);
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\ProjectMilestoneConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ProjectMilestoneConfiguration : IEntityTypeConfiguration<ProjectMilestone>
{
    public void Configure(EntityTypeBuilder<ProjectMilestone> b)
    {
        b.ToTable("ProjectMilestones");
        b.HasKey(m => m.Id);
        b.Property(m => m.Title).IsRequired().HasMaxLength(300);
        b.Property(m => m.Description).HasMaxLength(2000);
        b.Property(m => m.DueDate).IsRequired();
        b.Property(m => m.Status).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(m => m.CreatedAt).IsRequired();
        b.Property(m => m.CreatedBy).HasMaxLength(450);
        b.Property(m => m.LastModifiedBy).HasMaxLength(450);

        b.HasOne(m => m.Project).WithMany(p => p.Milestones).HasForeignKey(m => m.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasIndex(m => new { m.ProjectId, m.DueDate }).HasDatabaseName("IX_Milestones_Project_DueDate");
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\CollaborationRequestConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class CollaborationRequestConfiguration : IEntityTypeConfiguration<CollaborationRequest>
{
    public void Configure(EntityTypeBuilder<CollaborationRequest> b)
    {
        b.ToTable("CollaborationRequests");
        b.HasKey(cr => cr.Id);
        b.Property(cr => cr.Message).HasMaxLength(2000);
        b.Property(cr => cr.ReviewerNote).HasMaxLength(1000);
        b.Property(cr => cr.Status).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(cr => cr.CreatedAt).IsRequired();
        b.Property(cr => cr.CreatedBy).HasMaxLength(450);
        b.Property(cr => cr.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(cr => new { cr.OpenRoleId, cr.ApplicantId }).IsUnique().HasDatabaseName("IX_CollaborationRequests_Role_Applicant");

        b.HasOne(cr => cr.Project).WithMany().HasForeignKey(cr => cr.ProjectId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(cr => cr.OpenRole).WithMany(r => r.Requests).HasForeignKey(cr => cr.OpenRoleId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(cr => cr.Applicant).WithMany(u => u.SentRequests).HasForeignKey(cr => cr.ApplicantId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(cr => cr.ReviewedBy).WithMany(u => u.ReceivedRequests).HasForeignKey(cr => cr.ReviewedById).OnDelete(DeleteBehavior.Restrict);
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\ReviewFeedbackConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ReviewFeedbackConfiguration : IEntityTypeConfiguration<ReviewFeedback>
{
    public void Configure(EntityTypeBuilder<ReviewFeedback> b)
    {
        b.ToTable("ReviewFeedbacks");
        b.HasKey(rf => rf.Id);
        b.Property(rf => rf.Comment).IsRequired().HasMaxLength(5000);
        b.Property(rf => rf.IsOfficialReview).HasDefaultValue(false);
        b.Property(rf => rf.IsEdited).HasDefaultValue(false);
        b.Property(rf => rf.CreatedAt).IsRequired();
        b.Property(rf => rf.CreatedBy).HasMaxLength(450);
        b.Property(rf => rf.LastModifiedBy).HasMaxLength(450);

        b.HasOne(rf => rf.Project).WithMany(p => p.Feedbacks).HasForeignKey(rf => rf.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasOne(rf => rf.Reviewer).WithMany(u => u.FeedbackGiven).HasForeignKey(rf => rf.ReviewerId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(rf => rf.ParentFeedback).WithMany(rf => rf.Replies).HasForeignKey(rf => rf.ParentFeedbackId).OnDelete(DeleteBehavior.Restrict);
        b.HasIndex(rf => rf.ProjectId).HasDatabaseName("IX_ReviewFeedbacks_ProjectId");
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\OpenRoleConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class OpenRoleConfiguration : IEntityTypeConfiguration<OpenRole>
{
    public void Configure(EntityTypeBuilder<OpenRole> b)
    {
        b.ToTable("OpenRoles");
        b.HasKey(r => r.Id);
        b.Property(r => r.RoleTitle).IsRequired().HasMaxLength(200);
        b.Property(r => r.Description).HasMaxLength(2000);
        b.Property(r => r.RequiredSkills).HasMaxLength(500);
        b.Property(r => r.IsFilled).HasDefaultValue(false);
        b.Property(r => r.IsOpenToAll).HasDefaultValue(true);
        b.Property(r => r.CreatedAt).IsRequired();
        b.Property(r => r.CreatedBy).HasMaxLength(450);
        b.Property(r => r.LastModifiedBy).HasMaxLength(450);

        b.HasOne(r => r.Project).WithMany(p => p.OpenRoles).HasForeignKey(r => r.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasIndex(r => new { r.ProjectId, r.IsFilled }).HasDatabaseName("IX_OpenRoles_Project_IsFilled");
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Configurations\BookmarkConfiguration.cs"] = """using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class BookmarkConfiguration : IEntityTypeConfiguration<Bookmark>
{
    public void Configure(EntityTypeBuilder<Bookmark> b)
    {
        b.ToTable("Bookmarks");
        b.HasKey(bk => bk.Id);
        b.Property(bk => bk.CreatedAt).IsRequired();
        b.Property(bk => bk.CreatedBy).HasMaxLength(450);
        b.Property(bk => bk.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(bk => new { bk.UserId, bk.ProjectId }).IsUnique().HasDatabaseName("IX_Bookmarks_User_Project");
        b.HasOne(bk => bk.User).WithMany(u => u.Bookmarks).HasForeignKey(bk => bk.UserId).OnDelete(DeleteBehavior.Cascade);
        b.HasOne(bk => bk.Project).WithMany(p => p.Bookmarks).HasForeignKey(bk => bk.ProjectId).OnDelete(DeleteBehavior.Cascade);
    }
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Repositories\GenericRepository.cs"] = """using System.Linq.Expressions;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Common;

namespace UniProjectHub.Infrastructure.Persistence.Repositories;

public class GenericRepository<T> : IRepository<T> where T : BaseEntity
{
    protected readonly AppDbContext _context;
    protected readonly DbSet<T> _dbSet;

    public GenericRepository(AppDbContext context)
    {
        _context = context;
        _dbSet = context.Set<T>();
    }

    public async Task<T?> GetByIdAsync(Guid id, CancellationToken ct = default) => await _dbSet.FindAsync([id], ct);
    public async Task<IEnumerable<T>> GetAllAsync(CancellationToken ct = default) => await _dbSet.AsNoTracking().ToListAsync(ct);
    public async Task<IEnumerable<T>> FindAsync(Expression<Func<T, bool>> predicate, CancellationToken ct = default)
        => await _dbSet.AsNoTracking().Where(predicate).ToListAsync(ct);
    public async Task<T?> FirstOrDefaultAsync(Expression<Func<T, bool>> predicate, CancellationToken ct = default)
        => await _dbSet.AsNoTracking().FirstOrDefaultAsync(predicate, ct);
    public async Task<bool> AnyAsync(Expression<Func<T, bool>> predicate, CancellationToken ct = default)
        => await _dbSet.AnyAsync(predicate, ct);
    public async Task<int> CountAsync(Expression<Func<T, bool>>? predicate = null, CancellationToken ct = default)
        => predicate is null ? await _dbSet.CountAsync(ct) : await _dbSet.CountAsync(predicate, ct);
    public async Task AddAsync(T entity, CancellationToken ct = default) => await _dbSet.AddAsync(entity, ct);
    public void Update(T entity) => _dbSet.Update(entity);
    public void Remove(T entity) => _dbSet.Remove(entity);
    public IQueryable<T> Query() => _dbSet.AsQueryable();
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Repositories\UnitOfWork.cs"] = """using Microsoft.EntityFrameworkCore.Storage;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Repositories;

public sealed class UnitOfWork : IUnitOfWork
{
    private readonly AppDbContext _context;
    private IDbContextTransaction? _transaction;

    public IRepository<University> Universities { get; }
    public IRepository<Project> Projects { get; }
    public IRepository<ProjectMember> ProjectMembers { get; }
    public IRepository<ProjectMilestone> ProjectMilestones { get; }
    public IRepository<CollaborationRequest> CollaborationRequests { get; }
    public IRepository<ReviewFeedback> ReviewFeedbacks { get; }
    public IRepository<OpenRole> OpenRoles { get; }
    public IRepository<Bookmark> Bookmarks { get; }

    public UnitOfWork(AppDbContext context)
    {
        _context = context;
        Universities = new GenericRepository<University>(context);
        Projects = new GenericRepository<Project>(context);
        ProjectMembers = new GenericRepository<ProjectMember>(context);
        ProjectMilestones = new GenericRepository<ProjectMilestone>(context);
        CollaborationRequests = new GenericRepository<CollaborationRequest>(context);
        ReviewFeedbacks = new GenericRepository<ReviewFeedback>(context);
        OpenRoles = new GenericRepository<OpenRole>(context);
        Bookmarks = new GenericRepository<Bookmark>(context);
    }

    public Task<int> SaveChangesAsync(CancellationToken ct = default) => _context.SaveChangesAsync(ct);
    public async Task BeginTransactionAsync(CancellationToken ct = default) => _transaction = await _context.Database.BeginTransactionAsync(ct);
    public async Task CommitAsync(CancellationToken ct = default)
    {
        await _context.SaveChangesAsync(ct);
        if (_transaction is not null) await _transaction.CommitAsync(ct);
    }
    public async Task RollbackAsync(CancellationToken ct = default)
    {
        if (_transaction is not null) await _transaction.RollbackAsync(ct);
    }
    public async ValueTask DisposeAsync()
    {
        if (_transaction is not null) await _transaction.DisposeAsync();
        await _context.DisposeAsync();
    }
}
"""

files[r"UniProjectHub.Infrastructure\Services\CurrentUserService.cs"] = """using System.Security.Claims;
using Microsoft.AspNetCore.Http;
using UniProjectHub.Application.Common.Interfaces;

namespace UniProjectHub.Infrastructure.Services;

public sealed class CurrentUserService : ICurrentUserService
{
    private readonly ClaimsPrincipal? _user;

    public CurrentUserService(IHttpContextAccessor accessor) => _user = accessor.HttpContext?.User;

    public Guid? UserId => _user?.FindFirstValue(ClaimTypes.NameIdentifier) is { } id ? Guid.Parse(id) : null;
    public string? UserName => _user?.FindFirstValue(ClaimTypes.Name);
    public string? Email => _user?.FindFirstValue(ClaimTypes.Email);
    public bool IsAuthenticated => _user?.Identity?.IsAuthenticated ?? false;
    public bool IsInRole(string role) => _user?.IsInRole(role) ?? false;
}
"""

files[r"UniProjectHub.Infrastructure\Services\SimilarityService.cs"] = """using System.Text.Json;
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
"""

files[r"UniProjectHub.Infrastructure\Identity\JwtSettings.cs"] = """namespace UniProjectHub.Infrastructure.Identity;

public sealed class JwtSettings
{
    public string Secret { get; init; } = default!;
    public string Issuer { get; init; } = default!;
    public string Audience { get; init; } = default!;
    public int ExpiryMinutes { get; init; } = 60;
}
"""

files[r"UniProjectHub.Infrastructure\Identity\JwtTokenGenerator.cs"] = """using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Text;
using Microsoft.Extensions.Options;
using Microsoft.IdentityModel.Tokens;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Identity;

public sealed class JwtTokenGenerator : IJwtTokenGenerator
{
    private readonly JwtSettings _settings;

    public JwtTokenGenerator(IOptions<JwtSettings> settings) => _settings = settings.Value;

    public string GenerateToken(ApplicationUser user, IEnumerable<string> roles)
    {
        var key = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(_settings.Secret));
        var creds = new SigningCredentials(key, SecurityAlgorithms.HmacSha256);
        var claims = new List<Claim>
        {
            new(JwtRegisteredClaimNames.Sub, user.Id.ToString()),
            new(JwtRegisteredClaimNames.Email, user.Email ?? string.Empty),
            new(JwtRegisteredClaimNames.Name, user.FullName),
            new(JwtRegisteredClaimNames.Jti, Guid.NewGuid().ToString()),
            new("university_id", user.UniversityId?.ToString() ?? string.Empty)
        };

        claims.AddRange(roles.Select(r => new Claim(ClaimTypes.Role, r)));

        var token = new JwtSecurityToken(
            _settings.Issuer,
            _settings.Audience,
            claims,
            expires: DateTime.UtcNow.AddMinutes(_settings.ExpiryMinutes),
            signingCredentials: creds);

        return new JwtSecurityTokenHandler().WriteToken(token);
    }
}
"""

files[r"UniProjectHub.Infrastructure\SignalR\CollaborationHub.cs"] = """using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.SignalR;
using Microsoft.Extensions.Logging;

namespace UniProjectHub.Infrastructure.SignalR;

[Authorize]
public sealed class CollaborationHub : Hub
{
    private readonly ILogger<CollaborationHub> _logger;

    public CollaborationHub(ILogger<CollaborationHub> logger) => _logger = logger;

    public override async Task OnConnectedAsync()
    {
        _logger.LogInformation("SignalR: User {Id} connected.", Context.UserIdentifier);
        await base.OnConnectedAsync();
    }

    public override async Task OnDisconnectedAsync(Exception? exception)
    {
        _logger.LogInformation("SignalR: User {Id} disconnected.", Context.UserIdentifier);
        await base.OnDisconnectedAsync(exception);
    }

    public async Task JoinProjectGroup(string projectId)
        => await Groups.AddToGroupAsync(Context.ConnectionId, $"project_{projectId}");

    public async Task LeaveProjectGroup(string projectId)
        => await Groups.RemoveFromGroupAsync(Context.ConnectionId, $"project_{projectId}");

    public async Task JoinUniversityGroup(string universityId)
        => await Groups.AddToGroupAsync(Context.ConnectionId, $"university_{universityId}");

    public async Task SendTypingIndicator(string projectId, bool isTyping)
        => await Clients.OthersInGroup($"project_{projectId}").SendAsync("UserTyping", Context.UserIdentifier, isTyping);
}
"""

files[r"UniProjectHub.Infrastructure\Persistence\Seeders\DatabaseSeeder.cs"] = """using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Infrastructure.Persistence.Seeders;

public static class DatabaseSeeder
{
    public static async Task SeedAsync(IServiceProvider services)
    {
        var logger = services.GetRequiredService<ILogger<AppDbContext>>();
        var db = services.GetRequiredService<AppDbContext>();
        var userManager = services.GetRequiredService<UserManager<ApplicationUser>>();
        var roleManager = services.GetRequiredService<RoleManager<IdentityRole<Guid>>>();

        logger.LogInformation("Running database seeder...");
        await SeedRolesAsync(roleManager);
        var universities = await SeedUniversitiesAsync(db, logger);
        var users = await SeedUsersAsync(userManager, universities, logger);
        await SeedProjectsAsync(db, users, universities, logger);
        logger.LogInformation("Database seeding complete.");
    }

    private static async Task SeedRolesAsync(RoleManager<IdentityRole<Guid>> rm)
    {
        foreach (var role in new[] { "Student", "Faculty", "CollegeAdmin", "SuperAdmin" })
        {
            if (!await rm.RoleExistsAsync(role))
                await rm.CreateAsync(new IdentityRole<Guid>(role));
        }
    }

    private static async Task<Dictionary<string, University>> SeedUniversitiesAsync(AppDbContext db, ILogger logger)
    {
        var result = new Dictionary<string, University>();
        var seeds = new[]
        {
            ("IIT Bombay", "iitb.ac.in", "IITB", "Mumbai"),
            ("VIT University", "vit.ac.in", "VIT", "Vellore"),
            ("NIT Trichy", "nitt.edu", "NITT", "Trichy")
        };

        foreach (var (name, domain, code, city) in seeds)
        {
            var ex = await db.Universities.FirstOrDefaultAsync(u => u.EmailDomain == domain);
            if (ex != null)
            {
                result[code] = ex;
                continue;
            }

            var uni = University.Create(name, domain, code, city);
            uni.Verify();
            await db.Universities.AddAsync(uni);
            result[code] = uni;
            logger.LogInformation("Seeded university: {Name}", name);
        }

        await db.SaveChangesAsync();
        return result;
    }

    private static async Task<Dictionary<string, ApplicationUser>> SeedUsersAsync(
        UserManager<ApplicationUser> um,
        Dictionary<string, University> unis,
        ILogger logger)
    {
        var result = new Dictionary<string, ApplicationUser>();
        var seeds = new[]
        {
            ("superadmin", "Platform Super Admin", "superadmin@uniprojecthub.dev", "Admin@1234!", "SuperAdmin", (string?)null, (string?)null, (int?)null),
            ("iitb_admin", "IITB College Admin", "admin@iitb.ac.in", "Admin@1234!", "CollegeAdmin", "IITB", "Administration", null),
            ("iitb_faculty", "Dr. Priya Sharma", "priya.sharma@iitb.ac.in", "Faculty@1234!", "Faculty", "IITB", "Computer Science", null),
            ("iitb_student", "Arjun Mehta", "arjun.mehta@iitb.ac.in", "Student@1234!", "Student", "IITB", "Computer Science", (int?)3),
            ("vit_student", "Sneha Reddy", "sneha.reddy@vit.ac.in", "Student@1234!", "Student", "VIT", "Information Tech", (int?)2),
            ("nitt_student", "Rahul Nair", "rahul.nair@nitt.edu", "Student@1234!", "Student", "NITT", "Electronics", (int?)4)
        };

        foreach (var (key, fullName, email, pw, role, uniKey, dept, year) in seeds)
        {
            var ex = await um.FindByEmailAsync(email);
            if (ex != null)
            {
                result[key] = ex;
                continue;
            }

            var user = new ApplicationUser
            {
                FullName = fullName,
                Email = email,
                UserName = email,
                Department = dept,
                AcademicYear = year,
                UniversityId = uniKey != null ? unis[uniKey].Id : null,
                EmailConfirmed = true
            };

            var r = await um.CreateAsync(user, pw);
            if (!r.Succeeded)
            {
                logger.LogWarning("Failed: {Email}", email);
                continue;
            }

            await um.AddToRoleAsync(user, role);
            result[key] = user;
            logger.LogInformation("Seeded user: {Email} [{Role}]", email, role);
        }

        return result;
    }

    private static async Task SeedProjectsAsync(
        AppDbContext db,
        Dictionary<string, ApplicationUser> users,
        Dictionary<string, University> unis,
        ILogger logger)
    {
        if (await db.Projects.AnyAsync()) return;

        var arjun = users["iitb_student"];
        var sneha = users["vit_student"];
        var rahul = users["nitt_student"];
        var priya = users["iitb_faculty"];

        var p1 = Project.Create(
            "AI-Powered Source Code Plagiarism Detector",
            "A deep learning system using BERT embeddings and AST analysis to detect plagiarism in student source code submissions across multiple programming languages.",
            2024,
            ProjectDomain.ArtificialIntelligence,
            unis["IITB"].Id,
            true);

        p1.UpdateDetails(
            p1.Title,
            p1.Abstract,
            "Full markdown description here.",
            "Python,PyTorch,BERT,FastAPI,React,PostgreSQL",
            ProjectDomain.ArtificialIntelligence,
            "https://github.com/sample/plagiarism",
            "https://demo.example.com",
            null,
            true);

        p1.SetKeywordFingerprint("{\"plagiarism\":0.15,\"code\":0.12,\"bert\":0.11}");
        p1.AssignMentor(priya.Id);
        p1.SubmitForReview();
        p1.Approve();
        await db.Projects.AddAsync(p1);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p1.Id, arjun.Id, MemberRole.Owner, "Lead Developer"));

        var m1a = ProjectMilestone.Create(p1.Id, "Dataset Collection", "Collect 10k submissions.", new DateOnly(2024, 2, 15));
        m1a.MarkComplete();
        var m1b = ProjectMilestone.Create(p1.Id, "BERT Fine-tuning", "Fine-tune BERT.", new DateOnly(2024, 4, 30));
        m1b.MarkComplete();
        var m1c = ProjectMilestone.Create(p1.Id, "API Development", "Build FastAPI backend.", new DateOnly(2024, 6, 15));
        m1c.Start();

        await db.ProjectMilestones.AddRangeAsync(m1a, m1b, m1c);
        await db.OpenRoles.AddAsync(OpenRole.Create(p1.Id, "Frontend React Developer", "Build responsive UI.", "React,TypeScript,Tailwind"));

        var fb = ReviewFeedback.Create(p1.Id, priya.Id, "Excellent BERT integration. Highly recommend presenting at the symposium.", null, 91, true);
        await db.ReviewFeedbacks.AddAsync(fb);
        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p1.Title);

        var p2 = Project.Create(
            "IoT Smart Campus Energy Monitoring System",
            "An IoT platform that monitors real-time electricity consumption across campus buildings using ESP32 sensors, MQTT protocol, and an ML anomaly detection engine.",
            2024,
            ProjectDomain.IoT,
            unis["VIT"].Id,
            true);

        p2.UpdateDetails(p2.Title, p2.Abstract, null, "ESP32,MQTT,Node-RED,InfluxDB,Grafana,Python", ProjectDomain.IoT, "https://github.com/sample/energy", null, null, true);
        p2.SetKeywordFingerprint("{\"iot\":0.14,\"energy\":0.13,\"mqtt\":0.11}");
        p2.SubmitForReview();
        p2.Approve();
        await db.Projects.AddAsync(p2);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p2.Id, sneha.Id, MemberRole.Owner, "Lead Engineer"));

        var m2a = ProjectMilestone.Create(p2.Id, "Hardware Prototype", "Assemble ESP32 circuit.", new DateOnly(2024, 1, 20));
        m2a.MarkComplete();
        var m2b = ProjectMilestone.Create(p2.Id, "MQTT Setup", "Deploy broker and pipeline.", new DateOnly(2024, 3, 10));
        m2b.MarkComplete();

        await db.ProjectMilestones.AddRangeAsync(m2a, m2b);
        await db.OpenRoles.AddRangeAsync(
            OpenRole.Create(p2.Id, "Mobile App Developer", "Build Flutter dashboard.", "Flutter,Dart"),
            OpenRole.Create(p2.Id, "ML Engineer", "Improve anomaly detection.", "Python,Scikit-Learn"));

        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p2.Title);

        var p3 = Project.Create(
            "AI-Assisted UPI Transaction Expense Tracker",
            "A FinTech mobile app that uses NLP to auto-categorize UPI transactions from SMS messages and predicts monthly budgets using LSTM forecasting.",
            2023,
            ProjectDomain.FinTech,
            unis["NITT"].Id,
            true);

        p3.SetKeywordFingerprint("{\"upi\":0.16,\"transaction\":0.13,\"nlp\":0.11}");
        p3.SubmitForReview();
        p3.Approve();
        p3.Complete();
        await db.Projects.AddAsync(p3);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p3.Id, rahul.Id, MemberRole.Owner, "Full Stack Developer"));
        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p3.Title);

        var p4 = Project.Create(
            "Cross-University Hackathon Management Platform",
            "A web platform enabling universities to host hackathons end-to-end with team formation across institutions, online judging, mentor allocation, and certificate generation.",
            2025,
            ProjectDomain.WebDevelopment,
            unis["IITB"].Id,
            true);

        p4.SetKeywordFingerprint("{\"hackathon\":0.18,\"university\":0.14,\"platform\":0.12}");
        await db.Projects.AddAsync(p4);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p4.Id, arjun.Id, MemberRole.Owner, "Project Lead"));

        var r4a = OpenRole.Create(p4.Id, "Backend .NET Developer", "Build ASP.NET Core APIs.", "C#,.NET,EF Core,SignalR");
        var r4b = OpenRole.Create(p4.Id, "DevOps Engineer", "CI/CD with GitHub Actions.", "Docker,GitHub Actions,Nginx");
        var r4c = OpenRole.Create(p4.Id, "UI/UX Designer", "Design hackathon dashboard.", "Figma,Tailwind CSS");

        await db.OpenRoles.AddRangeAsync(r4a, r4b, r4c);
        await db.SaveChangesAsync();

        var collab = CollaborationRequest.Create(p4.Id, r4a.Id, sneha.Id, arjun.Id, "Hi! I have ASP.NET Core experience. Happy to contribute to the backend.");
        await db.CollaborationRequests.AddAsync(collab);
        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p4.Title);
    }
}
"""

# ==========================================
# API LAYER
# ==========================================

files[r"UniProjectHub.API\Models\ApiResponse.cs"] = """namespace UniProjectHub.API.Models;

public sealed class ApiResponse<T>
{
    public bool Success { get; init; } = true;
    public T? Data { get; init; }
    public string? Message { get; init; }
    public object? Meta { get; init; }

    public static ApiResponse<T> Ok(T data, string? message = null, object? meta = null) => new() { Data = data, Message = message, Meta = meta };
    public static ApiResponse<T> Created(T data, string? message = "Resource created successfully.") => new() { Data = data, Message = message };
}
"""

files[r"UniProjectHub.API\Middleware\GlobalExceptionMiddleware.cs"] = """using System.Net;
using System.Text.Json;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Domain.Exceptions;

namespace UniProjectHub.API.Middleware;

public sealed class GlobalExceptionMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<GlobalExceptionMiddleware> _logger;

    public GlobalExceptionMiddleware(RequestDelegate next, ILogger<GlobalExceptionMiddleware> logger)
    {
        _next = next;
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Unhandled: {Msg}", ex.Message);
            await HandleAsync(context, ex);
        }
    }

    private static async Task HandleAsync(HttpContext ctx, Exception ex)
    {
        var (status, title, errors) = ex switch
        {
            ValidationException ve => (HttpStatusCode.UnprocessableEntity, "Validation Failed", ve.Errors),
            NotFoundException => (HttpStatusCode.NotFound, "Not Found", (IDictionary<string, string[]>?)null),
            ForbiddenAccessException => (HttpStatusCode.Forbidden, "Access Denied", null),
            DomainException => (HttpStatusCode.BadRequest, "Business Rule Violation", null),
            DuplicateProjectException => (HttpStatusCode.Conflict, "Duplicate Project", null),
            _ => (HttpStatusCode.InternalServerError, "Unexpected Error", null)
        };

        ctx.Response.ContentType = "application/problem+json";
        ctx.Response.StatusCode = (int)status;

        var body = new
        {
            type = $"https://httpstatuses.com/{(int)status}",
            title,
            status = (int)status,
            detail = ex.Message,
            traceId = ctx.TraceIdentifier,
            errors
        };

        await ctx.Response.WriteAsync(JsonSerializer.Serialize(body, new JsonSerializerOptions
        {
            PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
            DefaultIgnoreCondition = System.Text.Json.Serialization.JsonIgnoreCondition.WhenWritingNull
        }));
    }
}
"""

files[r"UniProjectHub.API\Controllers\AuthController.cs"] = """using System.Security.Claims;
using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using UniProjectHub.API.Models;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Application.Features.Auth.Commands.Login;
using UniProjectHub.Application.Features.Auth.Commands.Register;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Produces("application/json")]
public sealed class AuthController : ControllerBase
{
    private readonly IMediator _mediator;

    public AuthController(IMediator mediator) => _mediator = mediator;

    [HttpPost("register")]
    [AllowAnonymous]
    public async Task<IActionResult> Register([FromBody] RegisterCommand command, CancellationToken ct)
    {
        var result = await _mediator.Send(command, ct);
        if (!result.Success) return BadRequest(new { result.Error });
        return StatusCode(201, ApiResponse<AuthResult>.Created(result));
    }

    [HttpPost("login")]
    [AllowAnonymous]
    public async Task<IActionResult> Login([FromBody] LoginCommand command, CancellationToken ct)
    {
        var result = await _mediator.Send(command, ct);
        if (!result.Success) return Unauthorized(new { result.Error });
        return Ok(ApiResponse<AuthResult>.Ok(result, "Login successful."));
    }

    [HttpGet("me")]
    [Authorize]
    public IActionResult Me() => Ok(ApiResponse<object>.Ok(new
    {
        UserId = User.FindFirstValue(ClaimTypes.NameIdentifier),
        Email = User.FindFirstValue(ClaimTypes.Email),
        Name = User.FindFirstValue(ClaimTypes.Name),
        Roles = User.Claims.Where(c => c.Type == ClaimTypes.Role).Select(c => c.Value).ToList(),
        UniversityId = User.FindFirstValue("university_id")
    }));
}
"""

files[r"UniProjectHub.API\Controllers\ProjectsController.cs"] = """using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using UniProjectHub.API.Models;
using UniProjectHub.Application.Common.Models;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Application.Features.Projects.Commands.CreateProject;
using UniProjectHub.Application.Features.Projects.Commands.SubmitForReview;
using UniProjectHub.Application.Features.Projects.Commands.UpdateProject;
using UniProjectHub.Application.Features.Projects.Queries.GetProjectById;
using UniProjectHub.Application.Features.Projects.Queries.GetProjects;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Authorize]
[Produces("application/json")]
public sealed class ProjectsController : ControllerBase
{
    private readonly IMediator _mediator;

    public ProjectsController(IMediator mediator) => _mediator = mediator;

    [HttpGet]
    [AllowAnonymous]
    public async Task<IActionResult> GetProjects(
        [FromQuery] int pageNumber = 1,
        [FromQuery] int pageSize = 20,
        [FromQuery] string? searchTerm = null,
        [FromQuery] Guid? universityId = null,
        [FromQuery] ProjectDomain? domain = null,
        [FromQuery] ProjectStatus? status = null,
        [FromQuery] int? academicYear = null,
        [FromQuery] string? techStack = null,
        [FromQuery] bool publicOnly = true,
        CancellationToken ct = default)
    {
        pageSize = Math.Clamp(pageSize, 1, 50);
        var result = await _mediator.Send(new GetProjectsQuery(
            pageNumber, pageSize, searchTerm, universityId, domain, status, academicYear, techStack, publicOnly), ct);

        return Ok(ApiResponse<PaginatedList<ProjectSummaryDto>>.Ok(result, meta: new
        {
            result.PageNumber,
            result.TotalPages,
            result.TotalCount,
            result.HasNext,
            result.HasPrevious
        }));
    }

    [HttpGet("{id:guid}")]
    [AllowAnonymous]
    public async Task<IActionResult> GetProject(Guid id, CancellationToken ct)
        => Ok(ApiResponse<ProjectDto>.Ok(await _mediator.Send(new GetProjectByIdQuery(id), ct)));

    [HttpPost]
    [Authorize(Roles = "Student")]
    public async Task<IActionResult> CreateProject([FromBody] CreateProjectCommand command, CancellationToken ct)
    {
        var result = await _mediator.Send(command, ct);
        if (result.IsDuplicate)
            return Conflict(new { title = "Duplicate Project", detail = "Too similar to an existing project.", warnings = result.SimilarityWarnings });

        return StatusCode(201, ApiResponse<ProjectDto>.Created(result.Project!, meta: new { similarityWarnings = result.SimilarityWarnings }));
    }

    [HttpPut("{id:guid}")]
    [Authorize(Roles = "Student,SuperAdmin")]
    public async Task<IActionResult> UpdateProject(Guid id, [FromBody] UpdateProjectRequest body, CancellationToken ct)
    {
        var cmd = new UpdateProjectCommand(id, body.Title, body.Abstract, body.Description, body.TechStack, body.Domain, body.RepositoryUrl, body.LiveDemoUrl, body.DocumentationUrl, body.IsPublic);
        return Ok(ApiResponse<ProjectDto>.Ok(await _mediator.Send(cmd, ct), "Project updated."));
    }

    [HttpPost("{id:guid}/submit")]
    [Authorize(Roles = "Student")]
    public async Task<IActionResult> Submit(Guid id, CancellationToken ct)
        => Ok(ApiResponse<bool>.Ok(await _mediator.Send(new SubmitProjectCommand(id), ct), "Submitted for review."));
}

public sealed record UpdateProjectRequest(
    string Title,
    string Abstract,
    string? Description,
    string? TechStack,
    ProjectDomain Domain,
    string? RepositoryUrl,
    string? LiveDemoUrl,
    string? DocumentationUrl,
    bool IsPublic);
"""

files[r"UniProjectHub.API\Controllers\CollaborationController.cs"] = """using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using UniProjectHub.API.Models;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Application.Features.Collaboration.Commands.RespondToRequest;
using UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Authorize]
[Produces("application/json")]
public sealed class CollaborationController : ControllerBase
{
    private readonly IMediator _mediator;

    public CollaborationController(IMediator mediator) => _mediator = mediator;

    [HttpPost("requests")]
    [Authorize(Roles = "Student")]
    public async Task<IActionResult> SendRequest([FromBody] SendCollaborationRequestCommand command, CancellationToken ct)
    {
        var result = await _mediator.Send(command, ct);
        return StatusCode(201, ApiResponse<CollaborationRequestDto>.Created(result));
    }

    [HttpPut("requests/{id:guid}/respond")]
    [Authorize(Roles = "Student,SuperAdmin")]
    public async Task<IActionResult> Respond(Guid id, [FromBody] RespondBody body, CancellationToken ct)
    {
        var result = await _mediator.Send(new RespondToRequestCommand(id, body.Accept, body.Note), ct);
        return Ok(ApiResponse<CollaborationRequestDto>.Ok(result, body.Accept ? "Request accepted." : "Request rejected."));
    }
}

public sealed record RespondBody(bool Accept, string? Note);
"""

files[r"UniProjectHub.API\Controllers\UniversitiesController.cs"] = """using Mapster;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.API.Models;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Produces("application/json")]
public sealed class UniversitiesController : ControllerBase
{
    private readonly IApplicationDbContext _db;

    public UniversitiesController(IApplicationDbContext db) => _db = db;

    [HttpGet]
    [AllowAnonymous]
    public async Task<IActionResult> GetAll(CancellationToken ct)
    {
        var unis = await _db.Universities.AsNoTracking().ToListAsync(ct);
        return Ok(ApiResponse<IEnumerable<UniversityDto>>.Ok(unis.Adapt<List<UniversityDto>>()));
    }

    [HttpGet("{id:guid}")]
    [AllowAnonymous]
    public async Task<IActionResult> GetById(Guid id, CancellationToken ct)
    {
        var uni = await _db.Universities.AsNoTracking().FirstOrDefaultAsync(u => u.Id == id, ct);
        if (uni is null) return NotFound();
        return Ok(ApiResponse<UniversityDto>.Ok(uni.Adapt<UniversityDto>()));
    }
}
"""

files[r"UniProjectHub.API\Extensions\ServiceCollectionExtensions.cs"] = """using System.Text;
using FluentValidation;
using Mapster;
using MapsterMapper;
using MediatR;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.IdentityModel.Tokens;
using Microsoft.OpenApi.Models;
using UniProjectHub.Application.Common.Behaviours;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.Mappings;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Infrastructure.Identity;
using UniProjectHub.Infrastructure.Persistence;
using UniProjectHub.Infrastructure.Persistence.Repositories;
using UniProjectHub.Infrastructure.Services;

namespace UniProjectHub.API.Extensions;

public static class ServiceCollectionExtensions
{
    public static IServiceCollection AddDatabase(this IServiceCollection services, IConfiguration configuration)
    {
        services.AddDbContext<AppDbContext>(options =>
            options.UseSqlServer(configuration.GetConnectionString("DefaultConnection"),
                sql => { sql.MigrationsAssembly("UniProjectHub.Infrastructure"); sql.EnableRetryOnFailure(5); }));
        services.AddScoped<IApplicationDbContext>(sp => sp.GetRequiredService<AppDbContext>());
        services.AddScoped<IUnitOfWork, UnitOfWork>();
        return services;
    }

    public static IServiceCollection AddIdentityServices(this IServiceCollection services)
    {
        services.AddIdentity<ApplicationUser, IdentityRole<Guid>>(o =>
        {
            o.Password.RequireDigit = true;
            o.Password.RequiredLength = 8;
            o.Password.RequireNonAlphanumeric = true;
            o.Password.RequireUppercase = true;
            o.User.RequireUniqueEmail = true;
            o.Lockout.MaxFailedAccessAttempts = 5;
            o.Lockout.DefaultLockoutTimeSpan = TimeSpan.FromMinutes(15);
        }).AddEntityFrameworkStores<AppDbContext>().AddDefaultTokenProviders();
        return services;
    }

    public static IServiceCollection AddJwtAuthentication(this IServiceCollection services, IConfiguration configuration)
    {
        var jwt = configuration.GetSection("JwtSettings").Get<JwtSettings>()!;
        services.Configure<JwtSettings>(configuration.GetSection("JwtSettings"));
        services.AddScoped<IJwtTokenGenerator, JwtTokenGenerator>();

        services.AddAuthentication(o =>
        {
            o.DefaultAuthenticateScheme = JwtBearerDefaults.AuthenticationScheme;
            o.DefaultChallengeScheme = JwtBearerDefaults.AuthenticationScheme;
        })
        .AddJwtBearer(o =>
        {
            o.RequireHttpsMetadata = false;
            o.SaveToken = true;
            o.TokenValidationParameters = new TokenValidationParameters
            {
                ValidateIssuer = true,
                ValidateAudience = true,
                ValidateLifetime = true,
                ValidateIssuerSigningKey = true,
                ValidIssuer = jwt.Issuer,
                ValidAudience = jwt.Audience,
                IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwt.Secret)),
                ClockSkew = TimeSpan.Zero
            };
            o.Events = new JwtBearerEvents
            {
                OnMessageReceived = ctx =>
                {
                    var t = ctx.Request.Query["access_token"];
                    if (!string.IsNullOrEmpty(t) && ctx.HttpContext.Request.Path.StartsWithSegments("/hubs"))
                        ctx.Token = t;
                    return Task.CompletedTask;
                }
            };
        });

        return services;
    }

    public static IServiceCollection AddMediatrWithBehaviours(this IServiceCollection services)
    {
        services.AddMediatR(cfg => cfg.RegisterServicesFromAssembly(typeof(Application.Features.Projects.Commands.CreateProject.CreateProjectCommandHandler).Assembly));
        services.AddTransient(typeof(IPipelineBehavior<,>), typeof(LoggingBehaviour<,>));
        services.AddTransient(typeof(IPipelineBehavior<,>), typeof(ValidationBehaviour<,>));
        return services;
    }

    public static IServiceCollection AddValidation(this IServiceCollection services)
    {
        services.AddValidatorsFromAssembly(typeof(Application.Features.Projects.Commands.CreateProject.CreateProjectCommandValidator).Assembly, includeInternalTypes: true);
        return services;
    }

    public static IServiceCollection AddMapster(this IServiceCollection services)
    {
        var config = TypeAdapterConfig.GlobalSettings;
        MappingProfile.RegisterMappings(config);
        services.AddSingleton(config);
        services.AddScoped<IMapper, ServiceMapper>();
        return services;
    }

    public static IServiceCollection AddApplicationServices(this IServiceCollection services)
    {
        services.AddHttpContextAccessor();
        services.AddScoped<ICurrentUserService, CurrentUserService>();
        services.AddScoped<ISimilarityService, SimilarityService>();
        return services;
    }

    public static IServiceCollection AddCorsPolicy(this IServiceCollection services, IConfiguration configuration)
    {
        var origins = configuration.GetSection("Cors:AllowedOrigins").Get<string[]>() ?? [];
        services.AddCors(o => o.AddPolicy("UniProjectHubCors",
            p => p.WithOrigins(origins).AllowAnyHeader().AllowAnyMethod().AllowCredentials()));
        return services;
    }

    public static IServiceCollection AddSwagger(this IServiceCollection services)
    {
        services.AddEndpointsApiExplorer();
        services.AddSwaggerGen(o =>
        {
            o.SwaggerDoc("v1", new OpenApiInfo { Title = "UniProjectHub API", Version = "v1", Description = "Online Integrated Platform for University & College Student Projects." });
            o.AddSecurityDefinition("Bearer", new OpenApiSecurityScheme { Description = "JWT: Bearer {token}", Name = "Authorization", In = ParameterLocation.Header, Type = SecuritySchemeType.ApiKey, Scheme = "Bearer" });
            o.AddSecurityRequirement(new OpenApiSecurityRequirement { { new OpenApiSecurityScheme { Reference = new OpenApiReference { Type = ReferenceType.SecurityScheme, Id = "Bearer" } }, Array.Empty<string>() } });
        });
        return services;
    }
}
"""

files[r"UniProjectHub.API\Program.cs"] = """using Serilog;
using UniProjectHub.API.Extensions;
using UniProjectHub.API.Middleware;
using UniProjectHub.Infrastructure.Persistence;
using UniProjectHub.Infrastructure.Persistence.Seeders;
using UniProjectHub.Infrastructure.SignalR;

Log.Logger = new LoggerConfiguration().WriteTo.Console().CreateBootstrapLogger();

try
{
    Log.Information("Starting UniProjectHub API...");
    var builder = WebApplication.CreateBuilder(args);
    builder.Host.UseSerilog((ctx, lc) => lc.ReadFrom.Configuration(ctx.Configuration));

    builder.Services
        .AddDatabase(builder.Configuration)
        .AddIdentityServices()
        .AddJwtAuthentication(builder.Configuration)
        .AddAuthorization()
        .AddMediatrWithBehaviours()
        .AddValidation()
        .AddMapster()
        .AddApplicationServices()
        .AddCorsPolicy(builder.Configuration)
        .AddSwagger()
        .AddSignalR();

    builder.Services.AddControllers().AddJsonOptions(o =>
    {
        o.JsonSerializerOptions.PropertyNamingPolicy = System.Text.Json.JsonNamingPolicy.CamelCase;
        o.JsonSerializerOptions.DefaultIgnoreCondition = System.Text.Json.Serialization.JsonIgnoreCondition.WhenWritingNull;
    });

    builder.Services.AddHealthChecks().AddDbContextCheck<AppDbContext>("database");

    var app = builder.Build();

    app.UseMiddleware<GlobalExceptionMiddleware>();

    if (app.Environment.IsDevelopment())
    {
        app.UseSwagger();
        app.UseSwaggerUI(o =>
        {
            o.SwaggerEndpoint("/swagger/v1/swagger.json", "UniProjectHub API v1");
            o.RoutePrefix = string.Empty;
        });
    }

    app.UseHttpsRedirection();
    app.UseSerilogRequestLogging();
    app.UseCors("UniProjectHubCors");
    app.UseAuthentication();
    app.UseAuthorization();
    app.MapControllers();
    app.MapHub<CollaborationHub>("/hubs/collaboration");
    app.MapHealthChecks("/health");

    // Seed database
    using (var scope = app.Services.CreateScope())
    {
        var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
        try
        {
            await db.Database.EnsureCreatedAsync();
            await DatabaseSeeder.SeedAsync(scope.ServiceProvider);
        }
        catch (Exception ex)
        {
            Log.Warning(ex, "Database auto-creation or seed warning (SQL Server may not be running locally).");
        }
    }

    app.Run();
}
catch (Exception ex) when (ex is not HostAbortedException)
{
    Log.Fatal(ex, "Host terminated unexpectedly.");
}
finally
{
    Log.CloseAndFlush();
}
"""

files[r"UniProjectHub.API\appsettings.json"] = """{
  "ConnectionStrings": {
    "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=UniProjectHubDb;Trusted_Connection=True;MultipleActiveResultSets=true;TrustServerCertificate=True"
  },
  "JwtSettings": {
    "Secret": "UniProjectHub_SuperSecret_Key_32Chars!",
    "Issuer": "UniProjectHub.API",
    "Audience": "UniProjectHub.Clients",
    "ExpiryMinutes": 60
  },
  "Cors": {
    "AllowedOrigins": [ "http://localhost:3000", "http://localhost:5173" ]
  },
  "SimilaritySettings": {
    "DuplicateThreshold": 0.90,
    "WarningThreshold": 0.65
  },
  "Serilog": {
    "MinimumLevel": {
      "Default": "Information",
      "Override": {
        "Microsoft": "Warning",
        "Microsoft.EntityFrameworkCore": "Warning"
      }
    },
    "WriteTo": [
      { "Name": "Console" },
      { "Name": "File", "Args": { "path": "logs/log-.txt", "rollingInterval": "Day" } }
    ]
  },
  "AllowedHosts": "*"
}
"""

files[r"UniProjectHub.API\appsettings.Development.json"] = """{
  "Serilog": {
    "MinimumLevel": {
      "Default": "Debug",
      "Override": {
        "Microsoft.EntityFrameworkCore.Database.Command": "Information"
      }
    }
  }
}
"""

# Write all files
for rel_path, content in files.items():
    full_path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"Created: {rel_path}")

print("All files generated successfully.")

