using MediatR;
using UniProjectHub.Application.DTOs;

namespace UniProjectHub.Application.Features.Collaboration.Commands.RespondToRequest;

public sealed record RespondToRequestCommand(Guid RequestId, bool Accept, string? Note) : IRequest<CollaborationRequestDto>;