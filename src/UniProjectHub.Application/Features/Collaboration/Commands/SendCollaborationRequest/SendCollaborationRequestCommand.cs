using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

public sealed record SendCollaborationRequestCommand(Guid ProjectId, Guid OpenRoleId, string? Message) : IRequest<CollaborationRequestDto>;