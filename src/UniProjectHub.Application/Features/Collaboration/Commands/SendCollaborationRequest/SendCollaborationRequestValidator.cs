using FluentValidation;

namespace UniProjectHub.Application.Features.Collaboration.Commands.SendCollaborationRequest;

public sealed class SendCollaborationRequestValidator : AbstractValidator<SendCollaborationRequestCommand>
{
    public SendCollaborationRequestValidator()
    {
        RuleFor(x => x.ProjectId).NotEmpty();
        RuleFor(x => x.OpenRoleId).NotEmpty();
        RuleFor(x => x.Message).MaximumLength(2000).When(x => x.Message is not null);
    }
}