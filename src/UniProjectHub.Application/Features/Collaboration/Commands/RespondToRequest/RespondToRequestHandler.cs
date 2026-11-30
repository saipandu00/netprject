using Mapster;
using MediatR;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Collaboration.Commands.RespondToRequest;

public sealed class RespondToRequestHandler : IRequestHandler<RespondToRequestCommand, CollaborationRequestDto>
{
    private readonly IUnitOfWork _uow;
    private readonly ICurrentUserService _currentUser;

    public RespondToRequestHandler(IUnitOfWork uow, ICurrentUserService currentUser)
    {
        _uow = uow;
        _currentUser = currentUser;
    }

    public async Task<CollaborationRequestDto> Handle(RespondToRequestCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var collab = await _uow.CollaborationRequests.Query()
            .Include(r => r.Project).ThenInclude(p => p.Members)
            .Include(r => r.OpenRole).Include(r => r.Applicant).ThenInclude(u => u.University)
            .FirstOrDefaultAsync(r => r.Id == request.RequestId, ct)
            ?? throw new NotFoundException(nameof(CollaborationRequest), request.RequestId);

        if (collab.ReviewedById != userId && !_currentUser.IsInRole("SuperAdmin"))
            throw new ForbiddenAccessException();

        if (request.Accept)
        {
            collab.Accept(request.Note);
            var newMember = ProjectMember.Create(collab.ProjectId, collab.ApplicantId, MemberRole.Contributor, collab.OpenRole.RoleTitle);
            await _uow.ProjectMembers.AddAsync(newMember, ct);
            collab.OpenRole.Fill();
            _uow.OpenRoles.Update(collab.OpenRole);
        }
        else
        {
            collab.Reject(request.Note);
        }

        _uow.CollaborationRequests.Update(collab);
        await _uow.SaveChangesAsync(ct);

        return collab.Adapt<CollaborationRequestDto>();
    }
}