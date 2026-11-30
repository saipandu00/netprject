using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Configurations;

public sealed class BookmarkConfiguration : IEntityTypeConfiguration<Bookmark>
{
    public void Configure(EntityTypeBuilder<Bookmark> b)
    {
        b.ToTable("Bookmarks");
        b.HasKey(bk => bk.Id);
        b.Property(bk => bk.CreatedAt).IsRequired();
        b.Property(bk => bk.CreatedBy).HasMaxLength(450);
        b.Property(bk => bk.LastModifiedBy).HasMaxLength(450);

        b.HasIndex(bk => new { bk.UserId, bk.ProjectId }).IsUnique().HasDatabaseName("IX_Bookmarks_User_Project");
        b.HasOne(bk => bk.User).WithMany(u => u.Bookmarks).HasForeignKey(bk => bk.UserId).OnDelete(DeleteBehavior.Cascade);
        b.HasOne(bk => bk.Project).WithMany(p => p.Bookmarks).HasForeignKey(bk => bk.ProjectId).OnDelete(DeleteBehavior.Cascade);
    }
}