namespace UniProjectHub.Application.DTOs;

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
    DateTimeOffset CreatedAt,
    string? RepositoryUrl = null,
    string? DocumentationUrl = null);

public sealed record ProjectMemberDto(Guid UserId, string FullName, string Role, string? Responsibility, string? UniversityName);
public sealed record ProjectMilestoneDto(Guid Id, string Title, string? Description, string Status, DateOnly DueDate, DateTimeOffset? CompletedAt);
public sealed record OpenRoleDto(Guid Id, string RoleTitle, string? Description, string? RequiredSkills, bool IsFilled, bool IsOpenToAll);