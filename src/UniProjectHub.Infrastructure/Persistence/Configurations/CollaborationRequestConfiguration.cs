using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class CollaborationRequestConfiguration : IEntityTypeConfiguration<CollaborationRequest>
{
    public void Configure(EntityTypeBuilder<CollaborationRequest> b)
    {
        b.ToTable("CollaborationRequests");
        b.HasKey(cr => cr.Id);
        b.Property(cr => cr.Message).HasMaxLength(2000);
        b.Property(cr => cr.ReviewerNote).HasMaxLength(1000);
        b.Property(cr => cr.Status).HasConversion<string>().HasMaxLength(30).IsRequired();
        b.Property(cr => cr.CreatedAt).IsRequired();
        b.Property(cr => cr.CreatedBy).HasMaxLength(450);
        b.Property(cr => cr.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(cr => new { cr.OpenRoleId, cr.ApplicantId }).IsUnique().HasDatabaseName("IX_CollaborationRequests_Role_Applicant");

        b.HasOne(cr => cr.Project).WithMany().HasForeignKey(cr => cr.ProjectId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(cr => cr.OpenRole).WithMany(r => r.Requests).HasForeignKey(cr => cr.OpenRoleId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(cr => cr.Applicant).WithMany(u => u.SentRequests).HasForeignKey(cr => cr.ApplicantId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(cr => cr.ReviewedBy).WithMany(u => u.ReceivedRequests).HasForeignKey(cr => cr.ReviewedById).OnDelete(DeleteBehavior.Restrict);
    }
}