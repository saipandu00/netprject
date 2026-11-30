using MediatR;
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