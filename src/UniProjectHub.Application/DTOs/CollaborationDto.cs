namespace UniProjectHub.Application.DTOs;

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