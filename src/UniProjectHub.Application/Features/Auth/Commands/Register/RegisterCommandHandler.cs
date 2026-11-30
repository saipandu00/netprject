using MediatR;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Features.Auth.Commands.Register;

public sealed class RegisterCommandHandler : IRequestHandler<RegisterCommand, AuthResult>
{
    private readonly UserManager<ApplicationUser> _userManager;
    private readonly IUnitOfWork _uow;
    private readonly IJwtTokenGenerator _jwt;

    public RegisterCommandHandler(UserManager<ApplicationUser> userManager, IUnitOfWork uow, IJwtTokenGenerator jwt)
    {
        _userManager = userManager;
        _uow = uow;
        _jwt = jwt;
    }

    public async Task<AuthResult> Handle(RegisterCommand request, CancellationToken ct)
    {
        University? university = null;
        var emailDomain = request.Email.Split('@').LastOrDefault()?.ToLowerInvariant();

        if (!string.IsNullOrWhiteSpace(request.UniversityName))
        {
            var cleanName = request.UniversityName.Trim();
            university = await _uow.Universities.Query()
                .FirstOrDefaultAsync(u => u.Name.ToLower() == cleanName.ToLower() || u.ShortCode.ToLower() == cleanName.ToLower(), ct);

            if (university == null)
            {
                var words = cleanName.Split(' ', StringSplitOptions.RemoveEmptyEntries);
                var baseCode = words.Length > 1 
                    ? string.Concat(words.Select(w => char.ToUpperInvariant(w[0]))) 
                    : cleanName.Length > 6 ? cleanName[..6].ToUpperInvariant() : cleanName.ToUpperInvariant();
                var cleanSlug = System.Text.RegularExpressions.Regex.Replace(cleanName.ToLowerInvariant(), @"[^a-z0-9]", "");
                if (string.IsNullOrWhiteSpace(cleanSlug)) cleanSlug = "campus";
                var baseSlug = cleanSlug;

                var shortCode = baseCode;
                var uDomain = $"{cleanSlug}.edu";

                int counter = 1;
                while (await _uow.Universities.Query().AnyAsync(u => u.ShortCode == shortCode || u.EmailDomain == uDomain, ct))
                {
                    shortCode = $"{baseCode}{counter}";
                    uDomain = $"{baseSlug}{counter}.edu";
                    counter++;
                }

                university = University.Create(cleanName, uDomain, shortCode, "Campus");
                university.Verify();
                await _uow.Universities.AddAsync(university, ct);
                await _uow.SaveChangesAsync(ct);
            }
        }

        if (university == null && request.UniversityId != Guid.Empty)
            university = await _uow.Universities.GetByIdAsync(request.UniversityId, ct);

        if (university == null && !string.IsNullOrEmpty(emailDomain))
            university = await _uow.Universities.Query().FirstOrDefaultAsync(u => u.EmailDomain == emailDomain, ct);

        if (university == null)
            university = await _uow.Universities.Query().FirstOrDefaultAsync(ct);

        if (university == null) return new AuthResult(false, null, "No universities configured.");

        var user = new ApplicationUser
        {
            FullName = request.FullName.Trim(),
            Email = request.Email.Trim().ToLowerInvariant(),
            UserName = request.Email.Trim().ToLowerInvariant(),
            UniversityId = university.Id
        };

        var result = await _userManager.CreateAsync(user, request.Password);
        if (!result.Succeeded)
            return new AuthResult(false, null, string.Join("; ", result.Errors.Select(e => e.Description)));

        var allowedRoles = new[] { "Student", "Faculty", "CollegeAdmin" };
        var role = allowedRoles.Contains(request.Role) ? request.Role : "Student";
        await _userManager.AddToRoleAsync(user, role);

        var roles = await _userManager.GetRolesAsync(user);
        var token = _jwt.GenerateToken(user, roles);

        return new AuthResult(true, token, null);
    }
}