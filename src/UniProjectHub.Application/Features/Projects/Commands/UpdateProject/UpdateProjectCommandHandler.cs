using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.UpdateProject;

public sealed class UpdateProjectCommandHandler : IRequestHandler<UpdateProjectCommand, ProjectDto>
{
    private readonly IUnitOfWork _uow;
    private readonly ISimilarityService _similarity;
    private readonly ICurrentUserService _currentUser;

    public UpdateProjectCommandHandler(IUnitOfWork uow, ISimilarityService similarity, ICurrentUserService currentUser)
    {
        _uow = uow;
        _similarity = similarity;
        _currentUser = currentUser;
    }

    public async Task<ProjectDto> Handle(UpdateProjectCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var project = await _uow.Projects.Query().Include(p => p.Members).Include(p => p.University)
            .FirstOrDefaultAsync(p => p.Id == request.ProjectId, ct) ?? throw new NotFoundException(nameof(Project), request.ProjectId);

        bool isOwner = project.Members.Any(m => m.UserId == userId && m.Role == MemberRole.Owner);
        if (!isOwner && !_currentUser.IsInRole("SuperAdmin")) throw new ForbiddenAccessException();

        if (project.Status == ProjectStatus.Archived)
            throw new Domain.Exceptions.DomainException("Archived projects cannot be edited.");

        project.UpdateDetails(request.Title, request.Abstract, request.Description, request.TechStack, request.Domain,
            request.RepositoryUrl, request.LiveDemoUrl, request.DocumentationUrl, request.IsPublic);

        var fp = await _similarity.BuildFingerprintAsync(request.Title, request.Abstract, ct);
        project.SetKeywordFingerprint(fp);

        _uow.Projects.Update(project);
        await _uow.SaveChangesAsync(ct);

        return project.Adapt<ProjectDto>();
    }
}