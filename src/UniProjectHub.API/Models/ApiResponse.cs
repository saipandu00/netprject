namespace UniProjectHub.API.Models;

public sealed class ApiResponse<T>
{
    public bool Success { get; init; } = true;
    public T? Data { get; init; }
    public string? Message { get; init; }
    public object? Meta { get; init; }

    public static ApiResponse<T> Ok(T data, string? message = null, object? meta = null)
        => new() { Data = data, Message = message, Meta = meta };

    public static ApiResponse<T> Created(T data, string? message = "Resource created successfully.", object? meta = null)
        => new() { Data = data, Message = message, Meta = meta };
}
