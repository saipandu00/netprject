using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjectById;

public sealed record GetProjectByIdQuery(Guid ProjectId) : IRequest<ProjectDto>;