using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.SubmitForReview;

public sealed class SubmitProjectCommandHandler : IRequestHandler<SubmitProjectCommand, bool>
{
    private readonly IUnitOfWork _uow;
    private readonly ICurrentUserService _currentUser;

    public SubmitProjectCommandHandler(IUnitOfWork uow, ICurrentUserService currentUser)
    {
        _uow = uow;
        _currentUser = currentUser;
    }

    public async Task<bool> Handle(SubmitProjectCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var project = await _uow.Projects.Query().Include(p => p.Members)
            .FirstOrDefaultAsync(p => p.Id == request.ProjectId, ct) ?? throw new NotFoundException(nameof(Project), request.ProjectId);

        if (!project.Members.Any(m => m.UserId == userId && m.Role == MemberRole.Owner))
            throw new ForbiddenAccessException();

        project.SubmitForReview();
        _uow.Projects.Update(project);
        await _uow.SaveChangesAsync(ct);
        return true;
    }
}