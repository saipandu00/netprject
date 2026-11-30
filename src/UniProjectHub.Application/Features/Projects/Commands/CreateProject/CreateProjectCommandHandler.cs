using Mapster;
using MediatR;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Application.Features.Projects.Commands.CreateProject;

public sealed class CreateProjectCommandHandler : IRequestHandler<CreateProjectCommand, CreateProjectResult>
{
    private readonly IUnitOfWork _uow;
    private readonly ISimilarityService _similarity;
    private readonly ICurrentUserService _currentUser;
    private readonly UserManager<ApplicationUser> _userManager;

    public CreateProjectCommandHandler(
        IUnitOfWork uow,
        ISimilarityService similarity,
        ICurrentUserService currentUser,
        UserManager<ApplicationUser> userManager)
    {
        _uow = uow;
        _similarity = similarity;
        _currentUser = currentUser;
        _userManager = userManager;
    }

    public async Task<CreateProjectResult> Handle(CreateProjectCommand request, CancellationToken ct)
    {
        var userId = _currentUser.UserId ?? throw new ForbiddenAccessException();
        var user = await _userManager.FindByIdAsync(userId.ToString()) ?? throw new NotFoundException(nameof(ApplicationUser), userId);
        
        Guid? universityId = null;

        if (!string.IsNullOrWhiteSpace(request.UniversityName))
        {
            var cleanName = request.UniversityName.Trim();
            var existingUni = await _uow.Universities.Query()
                .FirstOrDefaultAsync(u => u.Name.ToLower() == cleanName.ToLower() || u.ShortCode.ToLower() == cleanName.ToLower(), ct);

            if (existingUni != null)
            {
                universityId = existingUni.Id;
            }
            else
            {
                var words = cleanName.Split(' ', StringSplitOptions.RemoveEmptyEntries);
                var baseCode = words.Length > 1 
                    ? string.Concat(words.Select(w => char.ToUpperInvariant(w[0]))) 
                    : cleanName.Length > 6 ? cleanName[..6].ToUpperInvariant() : cleanName.ToUpperInvariant();
                var cleanSlug = System.Text.RegularExpressions.Regex.Replace(cleanName.ToLowerInvariant(), @"[^a-z0-9]", "");
                if (string.IsNullOrWhiteSpace(cleanSlug)) cleanSlug = "campus";
                var baseSlug = cleanSlug;

                var shortCode = baseCode;
                var emailDomain = $"{cleanSlug}.edu";

                int counter = 1;
                while (await _uow.Universities.Query().AnyAsync(u => u.ShortCode == shortCode || u.EmailDomain == emailDomain, ct))
                {
                    shortCode = $"{baseCode}{counter}";
                    emailDomain = $"{baseSlug}{counter}.edu";
                    counter++;
                }

                var newUni = University.Create(cleanName, emailDomain, shortCode, "Campus");
                newUni.Verify();
                await _uow.Universities.AddAsync(newUni, ct);
                await _uow.SaveChangesAsync(ct);
                universityId = newUni.Id;
            }
        }
        else if (request.UniversityId.HasValue && request.UniversityId.Value != Guid.Empty)
        {
            universityId = request.UniversityId;
        }
        else
        {
            universityId = user.UniversityId;
        }

        if (universityId is null || universityId == Guid.Empty)
        {
            var firstUni = await _uow.Universities.Query().FirstOrDefaultAsync(ct);
            universityId = firstUni?.Id ?? throw new Domain.Exceptions.DomainException("No university registered on platform.");
        }

        if (user.UniversityId == null || user.UniversityId == Guid.Empty)
        {
            user.UniversityId = universityId;
            await _userManager.UpdateAsync(user);
        }

        var hits = await _similarity.FindSimilarAsync(request.Title, request.Abstract, 0.65, ct: ct);
        var warnings = hits.Select(h => new SimilarityHitDto(h.ProjectId, h.Title, h.Score,
            $"Your project is {h.Score:P0} similar to '{h.Title}'. Please differentiate.")).ToList();

        if (hits.Any(h => h.Score >= 0.90))
            return new CreateProjectResult(null, warnings, true);

        var project = Project.Create(request.Title, request.Abstract, request.AcademicYear, request.Domain, universityId.Value, request.IsPublic);
        project.UpdateDetails(request.Title, request.Abstract, request.Description, request.TechStack, request.Domain, request.RepositoryUrl, request.LiveDemoUrl, request.DocumentationUrl, request.IsPublic);

        var fingerprint = await _similarity.BuildFingerprintAsync(request.Title, request.Abstract, ct);
        project.SetKeywordFingerprint(fingerprint);

        await _uow.Projects.AddAsync(project, ct);
        await _uow.SaveChangesAsync(ct);

        var ownerMember = ProjectMember.Create(project.Id, userId, MemberRole.Owner, "Project Owner");
        await _uow.ProjectMembers.AddAsync(ownerMember, ct);
        await _uow.SaveChangesAsync(ct);

        var saved = await _uow.Projects.Query()
            .Include(p => p.University).Include(p => p.Members).ThenInclude(m => m.User).ThenInclude(u => u.University)
            .Include(p => p.Milestones).Include(p => p.OpenRoles)
            .FirstOrDefaultAsync(p => p.Id == project.Id, ct);

        return new CreateProjectResult(saved!.Adapt<ProjectDto>(), warnings, false);
    }
}