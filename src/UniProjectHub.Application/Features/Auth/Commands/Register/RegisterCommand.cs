using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Auth.Commands.Register;

public sealed record RegisterCommand(
    string FullName,
    string Email,
    string Password,
    Guid UniversityId,
    string Role = "Student",
    string? UniversityName = null) : IRequest<AuthResult>;