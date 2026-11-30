using MediatR;
using Microsoft.Extensions.Logging;
using UniProjectHub.Application.Common.Interfaces;

namespace UniProjectHub.Application.Common.Behaviours;

public sealed class LoggingBehaviour<TRequest, TResponse> : IPipelineBehavior<TRequest, TResponse> where TRequest : notnull
{
    private readonly ILogger<LoggingBehaviour<TRequest, TResponse>> _logger;
    private readonly ICurrentUserService _currentUser;

    public LoggingBehaviour(ILogger<LoggingBehaviour<TRequest, TResponse>> logger, ICurrentUserService currentUser)
    {
        _logger = logger;
        _currentUser = currentUser;
    }

    public async Task<TResponse> Handle(TRequest request, RequestHandlerDelegate<TResponse> next, CancellationToken cancellationToken)
    {
        var name = typeof(TRequest).Name;
        var userId = _currentUser.UserId?.ToString() ?? "anonymous";

        _logger.LogInformation("[MediatR] Handling {Request} | User: {UserId}", name, userId);
        var response = await next();
        _logger.LogInformation("[MediatR] Handled  {Request} | User: {UserId}", name, userId);

        return response;
    }
}