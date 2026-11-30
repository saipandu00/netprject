using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.SignalR;
using Microsoft.Extensions.Logging;

namespace UniProjectHub.Infrastructure.SignalR;

[Authorize]
public sealed class CollaborationHub : Hub
{
    private readonly ILogger<CollaborationHub> _logger;

    public CollaborationHub(ILogger<CollaborationHub> logger) => _logger = logger;

    public override async Task OnConnectedAsync()
    {
        _logger.LogInformation("SignalR: User {Id} connected.", Context.UserIdentifier);
        await base.OnConnectedAsync();
    }

    public override async Task OnDisconnectedAsync(Exception? exception)
    {
        _logger.LogInformation("SignalR: User {Id} disconnected.", Context.UserIdentifier);
        await base.OnDisconnectedAsync(exception);
    }

    public async Task JoinProjectGroup(string projectId)
        => await Groups.AddToGroupAsync(Context.ConnectionId, $"project_{projectId}");

    public async Task LeaveProjectGroup(string projectId)
        => await Groups.RemoveFromGroupAsync(Context.ConnectionId, $"project_{projectId}");

    public async Task JoinUniversityGroup(string universityId)
        => await Groups.AddToGroupAsync(Context.ConnectionId, $"university_{universityId}");

    public async Task SendTypingIndicator(string projectId, bool isTyping)
        => await Clients.OthersInGroup($"project_{projectId}").SendAsync("UserTyping", Context.UserIdentifier, isTyping);
}