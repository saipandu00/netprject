using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

public sealed class SendCollaborationRequestHandler : IRequestHandler<SendCollaborationRequestCommand, CollaborationRequestDto>
{
    private readonly IUnitOfWork _uow;
    private readonly ICurrentUserService _currentUser;

    public SendCollaborationRequestHandler(IUnitOfWork uow, ICurrentUserService currentUser)
    {
        _uow = uow;
        _currentUser = currentUser;
    }

    public async Task<CollaborationRequestDto> Handle(SendCollaborationRequestCommand request, CancellationToken ct)
    {
        var applicantId = _currentUser.UserId ?? throw new ForbiddenAccessException();

        var openRole = await _uow.OpenRoles.Query()
            .Include(r => r.Project).ThenInclude(p => p.Members)
            .FirstOrDefaultAsync(r => r.Id == request.OpenRoleId && r.ProjectId == request.ProjectId, ct)
            ?? throw new NotFoundException(nameof(OpenRole), request.OpenRoleId);

        if (openRole.IsFilled) throw new Domain.Exceptions.DomainException("This role has already been filled.");
        if (openRole.Project.Members.Any(m => m.UserId == applicantId && m.IsActive))
            throw new Domain.Exceptions.DomainException("You are already a member of this project.");

        bool dup = await _uow.CollaborationRequests.AnyAsync(
            r => r.OpenRoleId == request.OpenRoleId && r.ApplicantId == applicantId && r.Status == CollaborationStatus.Pending, ct);
        if (dup) throw new Domain.Exceptions.DomainException("You already have a pending request for this role.");

        var owner = openRole.Project.Members.FirstOrDefault(m => m.Role == MemberRole.Owner)
            ?? throw new Domain.Exceptions.DomainException("Project has no owner.");

        var collab = CollaborationRequest.Create(request.ProjectId, request.OpenRoleId, applicantId, owner.UserId, request.Message);
        await _uow.CollaborationRequests.AddAsync(collab, ct);
        await _uow.SaveChangesAsync(ct);

        var saved = await _uow.CollaborationRequests.Query()
            .Include(r => r.Project).Include(r => r.OpenRole).Include(r => r.Applicant).ThenInclude(u => u.University)
            .FirstAsync(r => r.Id == collab.Id, ct);

        return saved.Adapt<CollaborationRequestDto>();
    }
}