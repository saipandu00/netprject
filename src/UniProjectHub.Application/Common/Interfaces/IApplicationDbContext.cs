using Microsoft.EntityFrameworkCore;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IApplicationDbContext
{
    DbSet<University> Universities { get; }
    DbSet<ApplicationUser> Users { get; }
    DbSet<Project> Projects { get; }
    DbSet<ProjectMember> ProjectMembers { get; }
    DbSet<ProjectMilestone> ProjectMilestones { get; }
    DbSet<CollaborationRequest> CollaborationRequests { get; }
    DbSet<ReviewFeedback> ReviewFeedbacks { get; }
    DbSet<OpenRole> OpenRoles { get; }
    DbSet<Bookmark> Bookmarks { get; }

    Task<int> SaveChangesAsync(CancellationToken cancellationToken = default);
}