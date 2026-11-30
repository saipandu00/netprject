namespace UniProjectHub.Application.DTOs;

public sealed record AuthResult(bool Success, string? Token, string? Error);