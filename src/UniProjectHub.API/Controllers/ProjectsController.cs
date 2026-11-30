using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.API.Models;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.Common.Models;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Application.Features.Projects.Commands.CreateProject;
using UniProjectHub.Application.Features.Projects.Commands.SubmitForReview;
using UniProjectHub.Application.Features.Projects.Commands.UpdateProject;
using UniProjectHub.Application.Features.Projects.Queries.GetProjectById;
using UniProjectHub.Application.Features.Projects.Queries.GetProjects;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;
using UniProjectHub.Infrastructure.Persistence;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Authorize]
[Produces("application/json")]
public sealed class ProjectsController : ControllerBase
{
    private readonly IMediator _mediator;

    public ProjectsController(IMediator mediator) => _mediator = mediator;

    [HttpGet]
    [AllowAnonymous]
    public async Task<IActionResult> GetProjects(
        [FromQuery] int pageNumber = 1,
        [FromQuery] int pageSize = 20,
        [FromQuery] string? searchTerm = null,
        [FromQuery] Guid? universityId = null,
        [FromQuery] ProjectDomain? domain = null,
        [FromQuery] ProjectStatus? status = null,
        [FromQuery] int? academicYear = null,
        [FromQuery] string? techStack = null,
        [FromQuery] bool publicOnly = true,
        CancellationToken ct = default)
    {
        pageSize = Math.Clamp(pageSize, 1, 50);
        var result = await _mediator.Send(new GetProjectsQuery(
            pageNumber, pageSize, searchTerm, universityId, domain, status, academicYear, techStack, publicOnly), ct);

        return Ok(ApiResponse<PaginatedList<ProjectSummaryDto>>.Ok(result, meta: new
        {
            result.PageNumber,
            result.TotalPages,
            result.TotalCount,
            result.HasNext,
            result.HasPrevious
        }));
    }

    [HttpGet("{id:guid}")]
    [AllowAnonymous]
    public async Task<IActionResult> GetProject(Guid id, CancellationToken ct)
        => Ok(ApiResponse<ProjectDto>.Ok(await _mediator.Send(new GetProjectByIdQuery(id), ct)));

    [HttpPost]
    [Authorize(Roles = "Student,SuperAdmin,Faculty")]
    public async Task<IActionResult> CreateProject([FromBody] CreateProjectCommand command, CancellationToken ct)
    {
        var result = await _mediator.Send(command, ct);
        if (result.IsDuplicate)
            return Conflict(new { title = "Duplicate Project", detail = "Too similar to an existing project.", warnings = result.SimilarityWarnings });

        return StatusCode(201, ApiResponse<ProjectDto>.Created(result.Project!, meta: new { similarityWarnings = result.SimilarityWarnings }));
    }

    [HttpPost("upload-code")]
    [Authorize]
    public async Task<IActionResult> UploadCodeFile(
        IFormFile file, 
        [FromServices] IWebHostEnvironment env, 
        CancellationToken ct)
    {
        if (file == null || file.Length == 0)
            return BadRequest(new { detail = "No code file provided." });

        if (file.Length > 100 * 1024 * 1024)
            return BadRequest(new { detail = "Project file size cannot exceed 100 MB." });

        var ext = Path.GetExtension(file.FileName).ToLowerInvariant();
        var allowed = new[] { ".zip", ".tar", ".gz", ".tgz", ".7z", ".rar" };
        if (!allowed.Contains(ext))
            return BadRequest(new { detail = $"Allowed code archive formats are: {string.Join(", ", allowed)}" });

        var root = env.WebRootPath ?? Path.Combine(Directory.GetCurrentDirectory(), "wwwroot");
        var uploadsDir = Path.Combine(root, "uploads", "code");
        Directory.CreateDirectory(uploadsDir);

        var safeFileName = $"{Guid.NewGuid():N}_{Path.GetFileName(file.FileName)}";
        var fullPath = Path.Combine(uploadsDir, safeFileName);

        using (var stream = new FileStream(fullPath, FileMode.Create))
        {
            await file.CopyToAsync(stream, ct);
        }

        var downloadUrl = $"/uploads/code/{safeFileName}";
        return Ok(ApiResponse<object>.Ok(new
        {
            fileUrl = downloadUrl,
            fileName = file.FileName,
            fileSize = file.Length
        }, "Project code uploaded successfully."));
    }

    [HttpPost("{id:guid}/upload-code")]
    [Authorize]
    public async Task<IActionResult> UploadProjectCode(
        Guid id,
        IFormFile file,
        [FromServices] IWebHostEnvironment env,
        [FromServices] AppDbContext db,
        CancellationToken ct)
    {
        if (file == null || file.Length == 0)
            return BadRequest(new { detail = "No code file provided." });

        var project = await db.Projects.FirstOrDefaultAsync(p => p.Id == id, ct);
        if (project == null) return NotFound();

        var ext = Path.GetExtension(file.FileName).ToLowerInvariant();
        var allowed = new[] { ".zip", ".tar", ".gz", ".tgz", ".7z", ".rar" };
        if (!allowed.Contains(ext))
            return BadRequest(new { detail = $"Allowed code archive formats are: {string.Join(", ", allowed)}" });

        var root = env.WebRootPath ?? Path.Combine(Directory.GetCurrentDirectory(), "wwwroot");
        var uploadsDir = Path.Combine(root, "uploads", "code");
        Directory.CreateDirectory(uploadsDir);

        var safeFileName = $"{Guid.NewGuid():N}_{Path.GetFileName(file.FileName)}";
        var fullPath = Path.Combine(uploadsDir, safeFileName);

        using (var stream = new FileStream(fullPath, FileMode.Create))
        {
            await file.CopyToAsync(stream, ct);
        }

        var downloadUrl = $"/uploads/code/{safeFileName}";
        project.UpdateDetails(
            project.Title, project.Abstract, project.Description, project.TechStack,
            project.Domain, project.RepositoryUrl, project.LiveDemoUrl, downloadUrl, project.IsPublic);

        await db.SaveChangesAsync(ct);

        return Ok(ApiResponse<object>.Ok(new
        {
            fileUrl = downloadUrl,
            fileName = file.FileName,
            fileSize = file.Length
        }, "Code attached to project successfully."));
    }

    [HttpPut("{id:guid}")]
    [Authorize(Roles = "Student,SuperAdmin")]
    public async Task<IActionResult> UpdateProject(Guid id, [FromBody] UpdateProjectRequest body, CancellationToken ct)
    {
        var cmd = new UpdateProjectCommand(id, body.Title, body.Abstract, body.Description, body.TechStack, body.Domain, body.RepositoryUrl, body.LiveDemoUrl, body.DocumentationUrl, body.IsPublic);
        return Ok(ApiResponse<ProjectDto>.Ok(await _mediator.Send(cmd, ct), "Project updated."));
    }

    [HttpPost("{id:guid}/submit")]
    [Authorize(Roles = "Student")]
    public async Task<IActionResult> Submit(Guid id, CancellationToken ct)
        => Ok(ApiResponse<bool>.Ok(await _mediator.Send(new SubmitProjectCommand(id), ct), "Submitted for review."));

    [HttpGet("{id:guid}/feedback")]
    [AllowAnonymous]
    public async Task<IActionResult> GetProjectFeedback(Guid id, [FromServices] AppDbContext db, CancellationToken ct)
    {
        var rawFeedback = await db.ReviewFeedbacks.AsNoTracking()
            .Where(f => f.ProjectId == id)
            .Include(f => f.Reviewer)
            .ToListAsync(ct);

        var feedback = rawFeedback
            .OrderByDescending(f => f.CreatedAt)
            .Select(f => new
            {
                f.Id,
                f.ProjectId,
                f.ReviewerId,
                ReviewerName = f.Reviewer != null ? f.Reviewer.FullName : "Anonymous Reviewer",
                ReviewerDepartment = f.Reviewer != null ? f.Reviewer.Department : null,
                f.Comment,
                f.Score,
                f.IsOfficialReview,
                f.CreatedAt
            })
            .ToList();

        return Ok(ApiResponse<object>.Ok(feedback));
    }

    [HttpPost("{id:guid}/feedback")]
    [Authorize(Roles = "Faculty,SuperAdmin,CollegeAdmin")]
    public async Task<IActionResult> AddFeedback(
        Guid id, 
        [FromBody] AddFeedbackRequest request, 
        [FromServices] AppDbContext db,
        [FromServices] ICurrentUserService currentUser,
        CancellationToken ct)
    {
        var userId = currentUser.UserId;
        if (userId == null) return Unauthorized();

        var isAuthorized = currentUser.IsInRole("Faculty") || currentUser.IsInRole("SuperAdmin") || currentUser.IsInRole("CollegeAdmin");
        if (!isAuthorized) return Forbid();

        var feedback = ReviewFeedback.Create(id, userId.Value, request.Comment, null, request.Score, true);
        
        await db.ReviewFeedbacks.AddAsync(feedback, ct);
        await db.SaveChangesAsync(ct);

        return Ok(ApiResponse<object>.Ok(new
        {
            feedback.Id,
            feedback.Comment,
            feedback.Score,
            feedback.IsOfficialReview,
            feedback.CreatedAt
        }, "Feedback posted successfully."));
    }

    [HttpGet("feedback/recent")]
    [AllowAnonymous]
    public async Task<IActionResult> GetRecentFeedback([FromServices] AppDbContext db, CancellationToken ct)
    {
        var rawFeedback = await db.ReviewFeedbacks.AsNoTracking()
            .Include(f => f.Project)
            .Include(f => f.Reviewer)
            .ToListAsync(ct);

        var feedback = rawFeedback
            .OrderByDescending(f => f.CreatedAt)
            .Take(30)
            .Select(f => new
            {
                f.Id,
                f.ProjectId,
                ProjectTitle = f.Project != null ? f.Project.Title : "Academic Project",
                ReviewerName = f.Reviewer != null ? f.Reviewer.FullName : "Faculty Reviewer",
                ReviewerDepartment = f.Reviewer != null ? f.Reviewer.Department : "Academic Department",
                f.Comment,
                f.Score,
                f.IsOfficialReview,
                f.CreatedAt
            })
            .ToList();

        return Ok(ApiResponse<object>.Ok(feedback));
    }
}

public sealed record AddFeedbackRequest(string Comment, int? Score = null);

public sealed record UpdateProjectRequest(
    string Title,
    string Abstract,
    string? Description,
    string? TechStack,
    ProjectDomain Domain,
    string? RepositoryUrl,
    string? LiveDemoUrl,
    string? DocumentationUrl,
    bool IsPublic);