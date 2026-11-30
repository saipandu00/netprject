namespace UniProjectHub.Application.DTOs;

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