using MediatR;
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
    Guid? UniversityId = null,
    string? UniversityName = null,
    string? DocumentationUrl = null,
    bool IsPublic = true) : IRequest<CreateProjectResult>;

public sealed record CreateProjectResult(ProjectDto? Project, IReadOnlyList<SimilarityHitDto> SimilarityWarnings, bool IsDuplicate);