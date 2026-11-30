using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ProjectMilestoneConfiguration : IEntityTypeConfiguration<ProjectMilestone>
{
    public void Configure(EntityTypeBuilder<ProjectMilestone> b)
    {
        b.ToTable("ProjectMilestones");
        b.HasKey(m => m.Id);
        b.Property(m => m.Title).IsRequired().HasMaxLength(300);
        b.Property(m => m.Description).HasMaxLength(2000);
        b.Property(m => m.DueDate).IsRequired();
        b.Property(m => m.Status).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(m => m.CreatedAt).IsRequired();
        b.Property(m => m.CreatedBy).HasMaxLength(450);
        b.Property(m => m.LastModifiedBy).HasMaxLength(450);

        b.HasOne(m => m.Project).WithMany(p => p.Milestones).HasForeignKey(m => m.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasIndex(m => new { m.ProjectId, m.DueDate }).HasDatabaseName("IX_Milestones_Project_DueDate");
    }
}