using System.Net;
using System.Text.Json;
using UniProjectHub.Application.Common.Exceptions;
using UniProjectHub.Domain.Exceptions;

namespace UniProjectHub.API.Middleware;

public sealed class GlobalExceptionMiddleware
{
    private readonly RequestDelegate _next;
    private readonly ILogger<GlobalExceptionMiddleware> _logger;

    public GlobalExceptionMiddleware(RequestDelegate next, ILogger<GlobalExceptionMiddleware> logger)
    {
        _next = next;
        _logger = logger;
    }

    public async Task InvokeAsync(HttpContext context)
    {
        try
        {
            await _next(context);
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Unhandled: {Msg}", ex.Message);
            await HandleAsync(context, ex);
        }
    }

    private static async Task HandleAsync(HttpContext ctx, Exception ex)
    {
        var (status, title, errors) = ex switch
        {
            ValidationException ve => (HttpStatusCode.UnprocessableEntity, "Validation Failed", ve.Errors),
            NotFoundException => (HttpStatusCode.NotFound, "Not Found", (IDictionary<string, string[]>?)null),
            ForbiddenAccessException => (HttpStatusCode.Forbidden, "Access Denied", null),
            DuplicateProjectException => (HttpStatusCode.Conflict, "Duplicate Project", null),
            DomainException => (HttpStatusCode.BadRequest, "Business Rule Violation", null),
            _ => (HttpStatusCode.InternalServerError, "Unexpected Error", null)
        };

        ctx.Response.ContentType = "application/problem+json";
        ctx.Response.StatusCode = (int)status;

        var body = new
        {
            type = $"https://httpstatuses.com/{(int)status}",
            title,
            status = (int)status,
            detail = ex.Message,
            traceId = ctx.TraceIdentifier,
            errors
        };

        await ctx.Response.WriteAsync(JsonSerializer.Serialize(body, new JsonSerializerOptions
        {
            PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
            DefaultIgnoreCondition = System.Text.Json.Serialization.JsonIgnoreCondition.WhenWritingNull
        }));
    }
}
