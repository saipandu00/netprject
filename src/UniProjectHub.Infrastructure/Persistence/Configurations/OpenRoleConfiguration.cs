using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class OpenRoleConfiguration : IEntityTypeConfiguration<OpenRole>
{
    public void Configure(EntityTypeBuilder<OpenRole> b)
    {
        b.ToTable("OpenRoles");
        b.HasKey(r => r.Id);
        b.Property(r => r.RoleTitle).IsRequired().HasMaxLength(200);
        b.Property(r => r.Description).HasMaxLength(2000);
        b.Property(r => r.RequiredSkills).HasMaxLength(500);
        b.Property(r => r.IsFilled).HasDefaultValue(false);
        b.Property(r => r.IsOpenToAll).HasDefaultValue(true);
        b.Property(r => r.CreatedAt).IsRequired();
        b.Property(r => r.CreatedBy).HasMaxLength(450);
        b.Property(r => r.LastModifiedBy).HasMaxLength(450);

        b.HasOne(r => r.Project).WithMany(p => p.OpenRoles).HasForeignKey(r => r.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasIndex(r => new { r.ProjectId, r.IsFilled }).HasDatabaseName("IX_OpenRoles_Project_IsFilled");
    }
}