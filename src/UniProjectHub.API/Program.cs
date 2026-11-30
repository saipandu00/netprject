using Serilog;
using UniProjectHub.API.Extensions;
using UniProjectHub.API.Middleware;
using UniProjectHub.Infrastructure.Persistence;
using UniProjectHub.Infrastructure.Persistence.Seeders;
using UniProjectHub.Infrastructure.SignalR;

Log.Logger = new LoggerConfiguration().WriteTo.Console().CreateBootstrapLogger();

try
{
    Log.Information("Starting UniProjectHub API...");
    var builder = WebApplication.CreateBuilder(args);
    builder.Host.UseSerilog((ctx, lc) => lc.ReadFrom.Configuration(ctx.Configuration));

    builder.Services
        .AddDatabase(builder.Configuration)
        .AddIdentityServices()
        .AddJwtAuthentication(builder.Configuration)
        .AddAuthorization()
        .AddMediatrWithBehaviours()
        .AddValidation()
        .AddMapster()
        .AddApplicationServices()
        .AddCorsPolicy(builder.Configuration)
        .AddSwagger()
        .AddSignalR();

    builder.Services.AddControllers().AddJsonOptions(o =>
    {
        o.JsonSerializerOptions.PropertyNamingPolicy = System.Text.Json.JsonNamingPolicy.CamelCase;
        o.JsonSerializerOptions.DefaultIgnoreCondition = System.Text.Json.Serialization.JsonIgnoreCondition.WhenWritingNull;
        o.JsonSerializerOptions.Converters.Add(new System.Text.Json.Serialization.JsonStringEnumConverter());
    });

    builder.Services.AddHealthChecks();

    var app = builder.Build();

    app.UseMiddleware<GlobalExceptionMiddleware>();

    if (app.Environment.IsDevelopment())
    {
        app.UseSwagger();
        app.UseSwaggerUI(o =>
        {
            o.SwaggerEndpoint("/swagger/v1/swagger.json", "UniProjectHub API v1");
            o.RoutePrefix = "swagger";
        });
    }

    app.UseDefaultFiles();
    app.UseStaticFiles();
    if (!app.Environment.IsDevelopment())
    {
        app.UseHttpsRedirection();
    }
    app.UseSerilogRequestLogging();
    app.UseCors("UniProjectHubCors");
    app.UseAuthentication();
    app.UseAuthorization();
    app.MapControllers();
    app.MapHub<CollaborationHub>("/hubs/collaboration");
    app.MapHealthChecks("/health");

    // Seed database
    using (var scope = app.Services.CreateScope())
    {
        var db = scope.ServiceProvider.GetRequiredService<AppDbContext>();
        try
        {
            await db.Database.EnsureCreatedAsync();
            await DatabaseSeeder.SeedAsync(scope.ServiceProvider);
        }
        catch (Exception ex)
        {
            Log.Warning(ex, "Database auto-creation or seed warning.");
        }
    }

    app.Run();
}
catch (Exception ex) when (ex is not HostAbortedException)
{
    Log.Fatal(ex, "Host terminated unexpectedly.");
}
finally
{
    Log.CloseAndFlush();
}
