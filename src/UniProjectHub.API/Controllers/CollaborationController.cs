using MediatR;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using UniProjectHub.API.Models;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Application.Features.Collaboration.Commands.RespondToRequest;
using UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

namespace UniProjectHub.API.Controllers;

[ApiController]
[Route("api/v1/[controller]")]
[Authorize]
[Produces("application/json")]
public sealed class CollaborationController : ControllerBase
{
    private readonly IMediator _mediator;

    public CollaborationController(IMediator mediator) => _mediator = mediator;

    [HttpPost("requests")]
    [Authorize(Roles = "Student")]
    public async Task<IActionResult> SendRequest([FromBody] SendCollaborationRequestCommand command, CancellationToken ct)
    {
        var result = await _mediator.Send(command, ct);
        return StatusCode(201, ApiResponse<CollaborationRequestDto>.Created(result));
    }

    [HttpPut("requests/{id:guid}/respond")]
    [Authorize(Roles = "Student,SuperAdmin")]
    public async Task<IActionResult> Respond(Guid id, [FromBody] RespondBody body, CancellationToken ct)
    {
        var result = await _mediator.Send(new RespondToRequestCommand(id, body.Accept, body.Note), ct);
        return Ok(ApiResponse<CollaborationRequestDto>.Ok(result, body.Accept ? "Request accepted." : "Request rejected."));
    }
}

public sealed record RespondBody(bool Accept, string? Note);