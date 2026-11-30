using UniProjectHub.Domain.Common;

namespace UniProjectHub.Domain.Events;

public sealed record ProjectCreatedEvent(Guid ProjectId) : IDomainEvent;
public sealed record ProjectSubmittedEvent(Guid ProjectId) : IDomainEvent;
public sealed record ProjectRejectedEvent(Guid ProjectId, string Reason) : IDomainEvent;
public sealed record CollaborationAcceptedEvent(Guid RequestId, Guid ProjectId, Guid ApplicantId) : IDomainEvent;