namespace UniProjectHub.Application.DTOs;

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