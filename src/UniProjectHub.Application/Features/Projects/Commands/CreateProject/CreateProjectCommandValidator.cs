using FluentValidation;

namespace UniProjectHub.Application.Features.Projects.Commands.CreateProject;

public sealed class CreateProjectCommandValidator : AbstractValidator<CreateProjectCommand>
{
    public CreateProjectCommandValidator()
    {
        RuleFor(x => x.Title).NotEmpty().MaximumLength(300);
        RuleFor(x => x.Abstract).NotEmpty().MinimumLength(20).MaximumLength(1500);
        RuleFor(x => x.AcademicYear).InclusiveBetween(2000, DateTime.UtcNow.Year + 5);
        RuleFor(x => x.Domain).IsInEnum();
        RuleFor(x => x.RepositoryUrl).Must(url => string.IsNullOrWhiteSpace(url) || Uri.TryCreate(url, UriKind.RelativeOrAbsolute, out _)).When(x => !string.IsNullOrWhiteSpace(x.RepositoryUrl));
    }
}