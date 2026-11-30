using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.Common.Models;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Projects.Queries.GetProjects;

public sealed class GetProjectsQueryHandler : IRequestHandler<GetProjectsQuery, PaginatedList<ProjectSummaryDto>>
{
    private readonly IApplicationDbContext _db;

    public GetProjectsQueryHandler(IApplicationDbContext db) => _db = db;

    public async Task<PaginatedList<ProjectSummaryDto>> Handle(GetProjectsQuery request, CancellationToken ct)
    {
        var query = _db.Projects.AsNoTracking().Include(p => p.University).AsQueryable();

        if (request.PublicOnly) query = query.Where(p => p.IsPublic);
        if (request.UniversityId.HasValue) query = query.Where(p => p.UniversityId == request.UniversityId);
        if (request.Domain.HasValue) query = query.Where(p => p.Domain == request.Domain);
        if (request.Status.HasValue) query = query.Where(p => p.Status == request.Status);
        if (request.AcademicYear.HasValue) query = query.Where(p => p.AcademicYear == request.AcademicYear);
        if (!string.IsNullOrWhiteSpace(request.TechStack))
            query = query.Where(p => p.TechStack != null && p.TechStack.Contains(request.TechStack));

        if (!string.IsNullOrWhiteSpace(request.SearchTerm))
        {
            var term = request.SearchTerm.Trim().ToLower();
            query = query.Where(p => EF.Functions.Like(p.Title.ToLower(), $"%{term}%") || EF.Functions.Like(p.Abstract.ToLower(), $"%{term}%"));
        }

        var totalCount = await query.CountAsync(ct);
        
        // Materialize and order via LINQ to Objects to remain fully portable across SQLite and SQL Server
        // (SQLite does not support DateTimeOffset expressions in SQL ORDER BY clauses)
        var allItems = await query.ToListAsync(ct);
        var pagedItems = allItems
            .OrderByDescending(p => p.CreatedAt)
            .Skip((request.PageNumber - 1) * request.PageSize)
            .Take(request.PageSize)
            .ToList();

        var dtoList = pagedItems.Select(p => new ProjectSummaryDto(
            p.Id,
            p.Title,
            p.Abstract,
            p.Status.ToString(),
            p.Domain.ToString(),
            p.University?.Name ?? "Unknown University",
            p.AcademicYear,
            p.BookmarkCount,
            p.IsPublic,
            p.CreatedAt,
            p.RepositoryUrl,
            p.DocumentationUrl)).ToList();

        return PaginatedList<ProjectSummaryDto>.Create(dtoList, totalCount, request.PageNumber, request.PageSize);
    }
}
