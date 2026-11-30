using UniProjectHub.Domain.Common;
using UniProjectHub.Domain.Enums;
using UniProjectHub.Domain.Events;
using UniProjectHub.Domain.Exceptions;

namespace UniProjectHub.Domain.Entities;

public class CollaborationRequest : BaseEntity, IAuditableEntity
{
    public Guid ProjectId { get; private set; }
    public Guid OpenRoleId { get; private set; }
    public Guid ApplicantId { get; private set; }
    public Guid ReviewedById { get; private set; }
    public string? Message { get; private set; }
    public CollaborationStatus Status { get; private set; } = CollaborationStatus.Pending;
    public string? ReviewerNote { get; private set; }
    public DateTimeOffset? ReviewedAt { get; private set; }

    public Project Project { get; private set; } = default!;
    public OpenRole OpenRole { get; private set; } = default!;
    public ApplicationUser Applicant { get; private set; } = default!;
    public ApplicationUser ReviewedBy { get; private set; } = default!;

    public DateTimeOffset CreatedAt { get; set; }
    public string? CreatedBy { get; set; }
    public DateTimeOffset? LastModifiedAt { get; set; }
    public string? LastModifiedBy { get; set; }

    private CollaborationRequest() { }

    public static CollaborationRequest Create(
        Guid projectId,
        Guid openRoleId,
        Guid applicantId,
        Guid reviewedById,
        string? message = null)
        => new()
        {
            ProjectId = projectId,
            OpenRoleId = openRoleId,
            ApplicantId = applicantId,
            ReviewedById = reviewedById,
            Message = message
        };

    public void Accept(string? note = null)
    {
        Status = CollaborationStatus.Accepted;
        ReviewerNote = note;
        ReviewedAt = DateTimeOffset.UtcNow;
        AddDomainEvent(new CollaborationAcceptedEvent(Id, ProjectId, ApplicantId));
    }

    public void Reject(string? note = null)
    {
        Status = CollaborationStatus.Rejected;
        ReviewerNote = note;
        ReviewedAt = DateTimeOffset.UtcNow;
    }

    public void Withdraw()
    {
        if (Status != CollaborationStatus.Pending)
            throw new DomainException("Can only withdraw a pending request.");
        Status = CollaborationStatus.Withdrawn;
    }
}