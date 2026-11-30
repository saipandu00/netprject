using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ProjectMemberConfiguration : IEntityTypeConfiguration<ProjectMember>
{
    public void Configure(EntityTypeBuilder<ProjectMember> b)
    {
        b.ToTable("ProjectMembers");
        b.HasKey(pm => pm.Id);
        b.Property(pm => pm.Role).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(pm => pm.Responsibility).HasMaxLength(200);
        b.Property(pm => pm.IsActive).HasDefaultValue(true);
        b.Property(pm => pm.JoinedAt).IsRequired();
        b.Property(pm => pm.CreatedAt).IsRequired();
        b.Property(pm => pm.CreatedBy).HasMaxLength(450);
        b.Property(pm => pm.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(pm => new { pm.ProjectId, pm.UserId }).IsUnique().HasDatabaseName("IX_ProjectMembers_Project_User");

        b.HasOne(pm => pm.Project).WithMany(p => p.Members).HasForeignKey(pm => pm.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasOne(pm => pm.User).WithMany(u => u.ProjectMemberships).HasForeignKey(pm => pm.UserId).OnDelete(DeleteBehavior.Restrict);
    }
}