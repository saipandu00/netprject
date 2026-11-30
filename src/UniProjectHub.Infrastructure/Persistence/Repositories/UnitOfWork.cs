using Microsoft.EntityFrameworkCore.Storage;
using UniProjectHub.Application.Common.Interfaces;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Infrastructure.Persistence.Repositories;

public sealed class UnitOfWork : IUnitOfWork
{
    private readonly AppDbContext _context;
    private IDbContextTransaction? _transaction;

    public IRepository<University> Universities { get; }
    public IRepository<Project> Projects { get; }
    public IRepository<ProjectMember> ProjectMembers { get; }
    public IRepository<ProjectMilestone> ProjectMilestones { get; }
    public IRepository<CollaborationRequest> CollaborationRequests { get; }
    public IRepository<ReviewFeedback> ReviewFeedbacks { get; }
    public IRepository<OpenRole> OpenRoles { get; }
    public IRepository<Bookmark> Bookmarks { get; }

    public UnitOfWork(AppDbContext context)
    {
        _context = context;
        Universities = new GenericRepository<University>(context);
        Projects = new GenericRepository<Project>(context);
        ProjectMembers = new GenericRepository<ProjectMember>(context);
        ProjectMilestones = new GenericRepository<ProjectMilestone>(context);
        CollaborationRequests = new GenericRepository<CollaborationRequest>(context);
        ReviewFeedbacks = new GenericRepository<ReviewFeedback>(context);
        OpenRoles = new GenericRepository<OpenRole>(context);
        Bookmarks = new GenericRepository<Bookmark>(context);
    }

    public Task<int> SaveChangesAsync(CancellationToken ct = default) => _context.SaveChangesAsync(ct);
    public async Task BeginTransactionAsync(CancellationToken ct = default) => _transaction = await _context.Database.BeginTransactionAsync(ct);
    public async Task CommitAsync(CancellationToken ct = default)
    {
        await _context.SaveChangesAsync(ct);
        if (_transaction is not null) await _transaction.CommitAsync(ct);
    }
    public async Task RollbackAsync(CancellationToken ct = default)
    {
        if (_transaction is not null) await _transaction.RollbackAsync(ct);
    }
    public async ValueTask DisposeAsync()
    {
        if (_transaction is not null) await _transaction.DisposeAsync();
        await _context.DisposeAsync();
    }
}