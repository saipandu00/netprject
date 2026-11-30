using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IJwtTokenGenerator
{
    string GenerateToken(ApplicationUser user, IEnumerable<string> roles);
}