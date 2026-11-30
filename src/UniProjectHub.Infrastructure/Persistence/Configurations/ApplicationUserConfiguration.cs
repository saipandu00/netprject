using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ApplicationUserConfiguration : IEntityTypeConfiguration<ApplicationUser>
{
    public void Configure(EntityTypeBuilder<ApplicationUser> b)
    {
        b.Property(u => u.FullName).IsRequired().HasMaxLength(200);
        b.Property(u => u.Bio).HasMaxLength(1000);
        b.Property(u => u.AvatarUrl).HasMaxLength(500);
        b.Property(u => u.ProfileUrl).HasMaxLength(500);
        b.Property(u => u.Skills).HasMaxLength(500);
        b.Property(u => u.Department).HasMaxLength(200);
        b.Property(u => u.IsActive).HasDefaultValue(true);
        b.Property(u => u.CreatedAt).IsRequired();
        b.Property(u => u.CreatedBy).HasMaxLength(450);
        b.Property(u => u.LastModifiedBy).HasMaxLength(450);

        b.HasOne(u => u.University).WithMany(u => u.Members).HasForeignKey(u => u.UniversityId).OnDelete(DeleteBehavior.SetNull);
        b.HasIndex(u => u.UniversityId).HasDatabaseName("IX_Users_UniversityId");
    }
}