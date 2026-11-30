using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class ReviewFeedbackConfiguration : IEntityTypeConfiguration<ReviewFeedback>
{
    public void Configure(EntityTypeBuilder<ReviewFeedback> b)
    {
        b.ToTable("ReviewFeedbacks");
        b.HasKey(rf => rf.Id);
        b.Property(rf => rf.Comment).IsRequired().HasMaxLength(5000);
        b.Property(rf => rf.IsOfficialReview).HasDefaultValue(false);
        b.Property(rf => rf.IsEdited).HasDefaultValue(false);
        b.Property(rf => rf.CreatedAt).IsRequired();
        b.Property(rf => rf.CreatedBy).HasMaxLength(450);
        b.Property(rf => rf.LastModifiedBy).HasMaxLength(450);

        b.HasOne(rf => rf.Project).WithMany(p => p.Feedbacks).HasForeignKey(rf => rf.ProjectId).OnDelete(DeleteBehavior.Cascade);
        b.HasOne(rf => rf.Reviewer).WithMany(u => u.FeedbackGiven).HasForeignKey(rf => rf.ReviewerId).OnDelete(DeleteBehavior.Restrict);
        b.HasOne(rf => rf.ParentFeedback).WithMany(rf => rf.Replies).HasForeignKey(rf => rf.ParentFeedbackId).OnDelete(DeleteBehavior.Restrict);
        b.HasIndex(rf => rf.ProjectId).HasDatabaseName("IX_ReviewFeedbacks_ProjectId");
    }
}