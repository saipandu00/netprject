using Mapster;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.API.Models;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Produces("application/json")]
public sealed class UniversitiesController : ControllerBase
{
    private readonly IApplicationDbContext _db;

    public UniversitiesController(IApplicationDbContext db) => _db = db;

    [HttpGet]
    [AllowAnonymous]
    public async Task<IActionResult> GetAll(CancellationToken ct)
    {
        var unis = await _db.Universities.AsNoTracking().ToListAsync(ct);
        return Ok(ApiResponse<IEnumerable<UniversityDto>>.Ok(unis.Adapt<List<UniversityDto>>()));
    }

    [HttpGet("{id:guid}")]
    [AllowAnonymous]
    public async Task<IActionResult> GetById(Guid id, CancellationToken ct)
    {
        var uni = await _db.Universities.AsNoTracking().FirstOrDefaultAsync(u => u.Id == id, ct);
        if (uni is null) return NotFound();
        return Ok(ApiResponse<UniversityDto>.Ok(uni.Adapt<UniversityDto>()));
    }
}