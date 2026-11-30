using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ProjectConfiguration : IEntityTypeConfiguration<Project>
{
    public void Configure(EntityTypeBuilder<Project> b)
    {
        b.ToTable("Projects");
        b.HasKey(p => p.Id);
        b.Property(p => p.Title).IsRequired().HasMaxLength(300);
        b.Property(p => p.Abstract).IsRequired().HasMaxLength(500);
        b.Property(p => p.Description).HasMaxLength(10_000);
        b.Property(p => p.TechStack).HasMaxLength(500);
        b.Property(p => p.RepositoryUrl).HasMaxLength(500);
        b.Property(p => p.LiveDemoUrl).HasMaxLength(500);
        b.Property(p => p.DocumentationUrl).HasMaxLength(500);
        b.Property(p => p.Status).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(p => p.Domain).HasConversion<string>().HasMaxLength(50).IsRequired();
        b.Property(p => p.IsPublic).HasDefaultValue(true);
        b.Property(p => p.BookmarkCount).HasDefaultValue(0);
        b.Property(p => p.AcademicYear).IsRequired();
        b.Property(p => p.CreatedAt).IsRequired();
        b.Property(p => p.CreatedBy).HasMaxLength(450);
        b.Property(p => p.LastModifiedBy).HasMaxLength(450);

        b.HasOne(p => p.University).WithMany(u => u.Projects).HasForeignKey(p => p.UniversityId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(p => p.Mentor).WithMany(u => u.MentoredProjects).HasForeignKey(p => p.MentorId).OnDelete(DeleteBehavior.SetNull);

        b.HasIndex(p => new { p.UniversityId, p.Status }).HasDatabaseName("IX_Projects_University_Status");
        b.HasIndex(p => p.Domain).HasDatabaseName("IX_Projects_Domain");
        b.HasIndex(p => p.AcademicYear).HasDatabaseName("IX_Projects_AcademicYear");
        b.HasIndex(p => p.IsPublic).HasDatabaseName("IX_Projects_IsPublic");
    }
}