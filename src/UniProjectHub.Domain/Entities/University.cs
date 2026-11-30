using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Entities;

public class University : BaseEntity, IAuditableEntity
{
    public string Name { get; private set; } = default!;
    public string EmailDomain { get; private set; } = default!;
    public string ShortCode { get; private set; } = default!;
    public string City { get; private set; } = default!;
    public string CountryCode { get; private set; } = "IN";
    public string? LogoUrl { get; private set; }
    public string? WebsiteUrl { get; private set; }
    public bool IsVerified { get; private set; } = false;
    public bool IsActive { get; private set; } = true;

    public ICollection<ApplicationUser> Members { get; private set; } = [];
    public ICollection<Project> Projects { get; private set; } = [];

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private University() { }

    public static University Create(
        string name,
        string emailDomain,
        string shortCode,
        string city,
        string countryCode = "IN",
        string? logoUrl = null,
        string? websiteUrl = null)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(name);
        ArgumentException.ThrowIfNullOrWhiteSpace(emailDomain);
        ArgumentException.ThrowIfNullOrWhiteSpace(shortCode);

        return new University
        {
            Name = name.Trim(),
            EmailDomain = emailDomain.Trim().ToLowerInvariant(),
            ShortCode = shortCode.Trim().ToUpperInvariant(),
            City = city.Trim(),
            CountryCode = countryCode.Trim().ToUpperInvariant(),
            LogoUrl = logoUrl,
            WebsiteUrl = websiteUrl
        };
    }

    public void Verify() => IsVerified = true;
    public void Deactivate() => IsActive = false;

    public void Update(string name, string city, string? logoUrl, string? websiteUrl)
    {
        Name = name.Trim();
        City = city.Trim();
        LogoUrl = logoUrl;
        WebsiteUrl = websiteUrl;
    }
}