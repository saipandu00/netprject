using FluentValidation;

namespace UniProjectHub.Application.Features.Projects.Commands.UpdateProject;

public sealed class UpdateProjectCommandValidator : AbstractValidator<UpdateProjectCommand>
{
    public UpdateProjectCommandValidator()
    {
        RuleFor(x => x.ProjectId).NotEmpty();
        RuleFor(x => x.Title).NotEmpty().MaximumLength(300);
        RuleFor(x => x.Abstract).NotEmpty().MinimumLength(50).MaximumLength(500);
        RuleFor(x => x.Domain).IsInEnum();
    }
}