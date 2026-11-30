using MediatR;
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