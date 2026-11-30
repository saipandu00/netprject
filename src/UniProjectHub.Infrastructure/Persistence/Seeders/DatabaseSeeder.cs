using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Logging;
using UniProjectHub.Domain.Entities;
using UniProjectHub.Domain.Enums;

namespace UniProjectHub.Infrastructure.Persistence.Seeders;

public static class DatabaseSeeder
{
    public static async Task SeedAsync(IServiceProvider services)
    {
        var logger = services.GetRequiredService<ILogger<AppDbContext>>();
        var db = services.GetRequiredService<AppDbContext>();
        var userManager = services.GetRequiredService<UserManager<ApplicationUser>>();
        var roleManager = services.GetRequiredService<RoleManager<IdentityRole<Guid>>>();

        logger.LogInformation("Running database seeder...");
        await SeedRolesAsync(roleManager);
        var universities = await SeedUniversitiesAsync(db, logger);
        var users = await SeedUsersAsync(userManager, universities, logger);
        await SeedProjectsAsync(db, users, universities, logger);
        await SeedFeedbackAsync(db, users, logger);
        logger.LogInformation("Database seeding complete.");
    }

    private static async Task SeedRolesAsync(RoleManager<IdentityRole<Guid>> rm)
    {
        foreach (var role in new[] { "Student", "Faculty", "CollegeAdmin", "SuperAdmin" })
        {
            if (!await rm.RoleExistsAsync(role))
                await rm.CreateAsync(new IdentityRole<Guid>(role));
        }
    }

    private static async Task<Dictionary<string, University>> SeedUniversitiesAsync(AppDbContext db, ILogger logger)
    {
        var result = new Dictionary<string, University>();
        var seeds = new[]
        {
            ("IIT Bombay", "iitb.ac.in", "IITB", "Mumbai"),
            ("VIT University", "vit.ac.in", "VIT", "Vellore"),
            ("NIT Trichy", "nitt.edu", "NITT", "Trichy")
        };

        foreach (var (name, domain, code, city) in seeds)
        {
            var ex = await db.Universities.FirstOrDefaultAsync(u => u.EmailDomain == domain);
            if (ex != null)
            {
                result[code] = ex;
                continue;
            }

            var uni = University.Create(name, domain, code, city);
            uni.Verify();
            await db.Universities.AddAsync(uni);
            result[code] = uni;
            logger.LogInformation("Seeded university: {Name}", name);
        }

        await db.SaveChangesAsync();
        return result;
    }

    private static async Task<Dictionary<string, ApplicationUser>> SeedUsersAsync(
        UserManager<ApplicationUser> um,
        Dictionary<string, University> unis,
        ILogger logger)
    {
        var result = new Dictionary<string, ApplicationUser>();
        var seeds = new[]
        {
            ("superadmin", "Platform Super Admin", "superadmin@uniprojecthub.dev", "Admin@1234!", "SuperAdmin", (string?)null, (string?)null, (int?)null),
            ("iitb_admin", "IITB College Admin", "admin@iitb.ac.in", "Admin@1234!", "CollegeAdmin", "IITB", "Administration", null),
            ("iitb_faculty", "Dr. Priya Sharma", "priya.sharma@iitb.ac.in", "Faculty@1234!", "Faculty", "IITB", "Computer Science", null),
            ("iitb_student", "Arjun Mehta", "arjun.mehta@iitb.ac.in", "Student@1234!", "Student", "IITB", "Computer Science", (int?)3),
            ("vit_student", "Sneha Reddy", "sneha.reddy@vit.ac.in", "Student@1234!", "Student", "VIT", "Information Tech", (int?)2),
            ("nitt_student", "Rahul Nair", "rahul.nair@nitt.edu", "Student@1234!", "Student", "NITT", "Electronics", (int?)4)
        };

        foreach (var (key, fullName, email, pw, role, uniKey, dept, year) in seeds)
        {
            var ex = await um.FindByEmailAsync(email);
            if (ex != null)
            {
                result[key] = ex;
                continue;
            }

            var user = new ApplicationUser
            {
                FullName = fullName,
                Email = email,
                UserName = email,
                Department = dept,
                AcademicYear = year,
                UniversityId = uniKey != null ? unis[uniKey].Id : null,
                EmailConfirmed = true
            };

            var r = await um.CreateAsync(user, pw);
            if (!r.Succeeded)
            {
                logger.LogWarning("Failed: {Email}", email);
                continue;
            }

            await um.AddToRoleAsync(user, role);
            result[key] = user;
            logger.LogInformation("Seeded user: {Email} [{Role}]", email, role);
        }

        return result;
    }

    private static async Task SeedProjectsAsync(
        AppDbContext db,
        Dictionary<string, ApplicationUser> users,
        Dictionary<string, University> unis,
        ILogger logger)
    {
        if (await db.Projects.AnyAsync()) return;

        var arjun = users["iitb_student"];
        var sneha = users["vit_student"];
        var rahul = users["nitt_student"];
        var priya = users["iitb_faculty"];

        var p1 = Project.Create(
            "AI-Powered Source Code Plagiarism Detector",
            "A deep learning system using BERT embeddings and AST analysis to detect plagiarism in student source code submissions across multiple programming languages.",
            2024,
            ProjectDomain.ArtificialIntelligence,
            unis["IITB"].Id,
            true);

        p1.UpdateDetails(
            p1.Title,
            p1.Abstract,
            "Full markdown description here.",
            "Python,PyTorch,BERT,FastAPI,React,PostgreSQL",
            ProjectDomain.ArtificialIntelligence,
            "https://github.com/sample/plagiarism",
            "https://demo.example.com",
            null,
            true);

        p1.SetKeywordFingerprint("""{"plagiarism":0.15,"code":0.12,"bert":0.11}""");
        p1.AssignMentor(priya.Id);
        p1.SubmitForReview();
        p1.Approve();
        await db.Projects.AddAsync(p1);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p1.Id, arjun.Id, MemberRole.Owner, "Lead Developer"));

        var m1a = ProjectMilestone.Create(p1.Id, "Dataset Collection", "Collect 10k submissions.", new DateOnly(2024, 2, 15));
        m1a.MarkComplete();
        var m1b = ProjectMilestone.Create(p1.Id, "BERT Fine-tuning", "Fine-tune BERT.", new DateOnly(2024, 4, 30));
        m1b.MarkComplete();
        var m1c = ProjectMilestone.Create(p1.Id, "API Development", "Build FastAPI backend.", new DateOnly(2024, 6, 15));
        m1c.Start();

        await db.ProjectMilestones.AddRangeAsync(m1a, m1b, m1c);
        await db.OpenRoles.AddAsync(OpenRole.Create(p1.Id, "Frontend React Developer", "Build responsive UI.", "React,TypeScript,Tailwind"));

        var fb = ReviewFeedback.Create(p1.Id, priya.Id, "Excellent BERT integration. Highly recommend presenting at the symposium.", null, 91, true);
        await db.ReviewFeedbacks.AddAsync(fb);
        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p1.Title);

        var p2 = Project.Create(
            "IoT Smart Campus Energy Monitoring System",
            "An IoT platform that monitors real-time electricity consumption across campus buildings using ESP32 sensors, MQTT protocol, and an ML anomaly detection engine.",
            2024,
            ProjectDomain.IoT,
            unis["VIT"].Id,
            true);

        p2.UpdateDetails(p2.Title, p2.Abstract, null, "ESP32,MQTT,Node-RED,InfluxDB,Grafana,Python", ProjectDomain.IoT, "https://github.com/sample/energy", null, null, true);
        p2.SetKeywordFingerprint("""{"iot":0.14,"energy":0.13,"mqtt":0.11}""");
        p2.SubmitForReview();
        p2.Approve();
        await db.Projects.AddAsync(p2);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p2.Id, sneha.Id, MemberRole.Owner, "Lead Engineer"));

        var m2a = ProjectMilestone.Create(p2.Id, "Hardware Prototype", "Assemble ESP32 circuit.", new DateOnly(2024, 1, 20));
        m2a.MarkComplete();
        var m2b = ProjectMilestone.Create(p2.Id, "MQTT Setup", "Deploy broker and pipeline.", new DateOnly(2024, 3, 10));
        m2b.MarkComplete();

        await db.ProjectMilestones.AddRangeAsync(m2a, m2b);
        await db.OpenRoles.AddRangeAsync(
            OpenRole.Create(p2.Id, "Mobile App Developer", "Build Flutter dashboard.", "Flutter,Dart"),
            OpenRole.Create(p2.Id, "ML Engineer", "Improve anomaly detection.", "Python,Scikit-Learn"));

        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p2.Title);

        var p3 = Project.Create(
            "AI-Assisted UPI Transaction Expense Tracker",
            "A FinTech mobile app that uses NLP to auto-categorize UPI transactions from SMS messages and predicts monthly budgets using LSTM forecasting.",
            2023,
            ProjectDomain.FinTech,
            unis["NITT"].Id,
            true);

        p3.SetKeywordFingerprint("""{"upi":0.16,"transaction":0.13,"nlp":0.11}""");
        p3.SubmitForReview();
        p3.Approve();
        p3.Complete();
        await db.Projects.AddAsync(p3);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p3.Id, rahul.Id, MemberRole.Owner, "Full Stack Developer"));
        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p3.Title);

        var p4 = Project.Create(
            "Cross-University Hackathon Management Platform",
            "A web platform enabling universities to host hackathons end-to-end with team formation across institutions, online judging, mentor allocation, and certificate generation.",
            2025,
            ProjectDomain.WebDevelopment,
            unis["IITB"].Id,
            true);

        p4.SetKeywordFingerprint("""{"hackathon":0.18,"university":0.14,"platform":0.12}""");
        await db.Projects.AddAsync(p4);
        await db.SaveChangesAsync();

        await db.ProjectMembers.AddAsync(ProjectMember.Create(p4.Id, arjun.Id, MemberRole.Owner, "Project Lead"));

        var r4a = OpenRole.Create(p4.Id, "Backend .NET Developer", "Build ASP.NET Core APIs.", "C#,.NET,EF Core,SignalR");
        var r4b = OpenRole.Create(p4.Id, "DevOps Engineer", "CI/CD with GitHub Actions.", "Docker,GitHub Actions,Nginx");
        var r4c = OpenRole.Create(p4.Id, "UI/UX Designer", "Design hackathon dashboard.", "Figma,Tailwind CSS");

        await db.OpenRoles.AddRangeAsync(r4a, r4b, r4c);
        await db.SaveChangesAsync();

        var collab = CollaborationRequest.Create(p4.Id, r4a.Id, sneha.Id, arjun.Id, "Hi! I have ASP.NET Core experience. Happy to contribute to the backend.");
        await db.CollaborationRequests.AddAsync(collab);

        var f1 = ReviewFeedback.Create(p1.Id, priya.Id, "Outstanding innovation on the Visual SLAM pipeline. The edge latency benchmarks on Jetson Nano are well documented. Recommend testing under low-light conditions.", null, 92, true);
        var f2 = ReviewFeedback.Create(p2.Id, priya.Id, "Good telemetry architecture using MQTT and InfluxDB. Please ensure encryption on MQTT transmission channels.", null, 85, true);
        await db.ReviewFeedbacks.AddRangeAsync(f1, f2);

        await db.SaveChangesAsync();
        logger.LogInformation("Seeded: {T}", p4.Title);
    }

    private static async Task SeedFeedbackAsync(AppDbContext db, Dictionary<string, ApplicationUser> users, ILogger logger)
    {
        if (await db.ReviewFeedbacks.AnyAsync()) return;

        var projects = await db.Projects.Take(3).ToListAsync();
        if (projects.Count == 0) return;

        var priya = users.GetValueOrDefault("iitb_faculty");
        if (priya == null) return;

        var feedbacks = new List<ReviewFeedback>
        {
            ReviewFeedback.Create(
                projects[0].Id, 
                priya.Id, 
                "Exceptional innovation on the algorithmic design. The benchmarking methodology and edge latency numbers are well-documented. Recommend low-light testing before defense.", 
                null, 
                92, 
                true)
        };

        if (projects.Count > 1)
        {
            feedbacks.Add(ReviewFeedback.Create(
                projects[1].Id, 
                priya.Id, 
                "Robust telemetry architecture with MQTT and InfluxDB. Please ensure end-to-end payload encryption for sensitive sensor packets.", 
                null, 
                88, 
                true));
        }

        if (projects.Count > 2)
        {
            feedbacks.Add(ReviewFeedback.Create(
                projects[2].Id, 
                priya.Id, 
                "The LSTM prediction model for recurring payments demonstrates solid cross-validation accuracy. Excellent practical deployment potential.", 
                null, 
                95, 
                true));
        }

        await db.ReviewFeedbacks.AddRangeAsync(feedbacks);
        await db.SaveChangesAsync();
        logger.LogInformation("Seeded {Count} faculty reviews.", feedbacks.Count);
    }
}