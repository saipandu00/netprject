using MediatR;

namespace UniProjectHub.Application.Features.Projects.Commands.SubmitForReview;

public sealed record SubmitProjectCommand(Guid ProjectId) : IRequest<bool>;