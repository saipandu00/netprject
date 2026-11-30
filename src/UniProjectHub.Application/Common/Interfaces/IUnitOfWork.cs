using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Common.Interfaces;

public interface IUnitOfWork : IAsyncDisposable
{
    IRepository<University> Universities { get; }
    IRepository<Project> Projects { get; }
    IRepository<ProjectMember> ProjectMembers { get; }
    IRepository<ProjectMilestone> ProjectMilestones { get; }
    IRepository<CollaborationRequest> CollaborationRequests { get; }
    IRepository<ReviewFeedback> ReviewFeedbacks { get; }
    IRepository<OpenRole> OpenRoles { get; }
    IRepository<Bookmark> Bookmarks { get; }

    Task<int> SaveChangesAsync(CancellationToken ct = default);
    Task BeginTransactionAsync(CancellationToken ct = default);
    Task CommitAsync(CancellationToken ct = default);
    Task RollbackAsync(CancellationToken ct = default);
}