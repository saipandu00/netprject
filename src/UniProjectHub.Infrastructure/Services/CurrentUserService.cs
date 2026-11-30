using System.Security.Claims;
using Microsoft.AspNetCore.Http;
using UniProjectHub.Application.Common.Interfaces;

namespace UniProjectHub.Infrastructure.Services;

public sealed class CurrentUserService : ICurrentUserService
{
    private readonly ClaimsPrincipal? _user;

    public CurrentUserService(IHttpContextAccessor accessor) => _user = accessor.HttpContext?.User;

    public Guid? UserId
    {
        get
        {
            var raw = _user?.FindFirstValue(ClaimTypes.NameIdentifier)
                      ?? _user?.FindFirstValue("sub")
                      ?? _user?.FindFirst(ClaimTypes.NameIdentifier)?.Value
                      ?? _user?.FindFirst("sub")?.Value;

            return raw != null && Guid.TryParse(raw, out var guid) ? guid : null;
        }
    }
    public string? UserName => _user?.FindFirstValue(ClaimTypes.Name);
    public string? Email => _user?.FindFirstValue(ClaimTypes.Email);
    public bool IsAuthenticated => _user?.Identity?.IsAuthenticated ?? false;
    public bool IsInRole(string role) => _user?.IsInRole(role) ?? false;
}