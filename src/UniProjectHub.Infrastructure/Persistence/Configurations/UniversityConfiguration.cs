using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class UniversityConfiguration : IEntityTypeConfiguration<University>
{
    public void Configure(EntityTypeBuilder<University> b)
    {
        b.ToTable("Universities");
        b.HasKey(u => u.Id);
        b.Property(u => u.Name).IsRequired().HasMaxLength(200);
        b.Property(u => u.EmailDomain).IsRequired().HasMaxLength(100);
        b.Property(u => u.ShortCode).IsRequired().HasMaxLength(20);
        b.Property(u => u.City).IsRequired().HasMaxLength(100);
        b.Property(u => u.CountryCode).IsRequired().HasMaxLength(2).HasDefaultValue("IN");
        b.Property(u => u.LogoUrl).HasMaxLength(500);
        b.Property(u => u.WebsiteUrl).HasMaxLength(500);
        b.Property(u => u.IsVerified).HasDefaultValue(false);
        b.Property(u => u.IsActive).HasDefaultValue(true);
        b.Property(u => u.CreatedAt).IsRequired();
        b.Property(u => u.CreatedBy).HasMaxLength(450);
        b.Property(u => u.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(u => u.EmailDomain).IsUnique().HasDatabaseName("IX_Universities_EmailDomain");
        b.HasIndex(u => u.ShortCode).IsUnique().HasDatabaseName("IX_Universities_ShortCode");
    }
}