using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjectById;

public sealed class GetProjectByIdQueryHandler : IRequestHandler<GetProjectByIdQuery, ProjectDto>
{
    private readonly IApplicationDbContext _db;

    public GetProjectByIdQueryHandler(IApplicationDbContext db) => _db = db;

    public async Task<ProjectDto> Handle(GetProjectByIdQuery request, CancellationToken ct)
    {
        var project = await _db.Projects.AsNoTracking()
            .Include(p => p.University)
            .Include(p => p.Mentor)
            .Include(p => p.Members.Where(m => m.IsActive)).ThenInclude(m => m.User).ThenInclude(u => u.University)
            .Include(p => p.Milestones)
            .Include(p => p.OpenRoles)
            .FirstOrDefaultAsync(p => p.Id == request.ProjectId, ct)
            ?? throw new NotFoundException(nameof(Project), request.ProjectId);

        return project.Adapt<ProjectDto>();
    }
}
