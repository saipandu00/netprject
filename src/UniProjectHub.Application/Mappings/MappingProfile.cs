using Mapster;
using UniProjectHub.Application.DTOs;
using UniProjectHub.Domain.Entities;

namespace UniProjectHub.Application.Mappings;

public static class MappingProfile
{
    public static void RegisterMappings(TypeAdapterConfig config)
    {
        config.NewConfig<University, UniversityDto>();

        config.NewConfig<Project, ProjectSummaryDto>()
            .Map(d => d.UniversityName, s => s.University.Name)
            .Map(d => d.Status, s => s.Status.ToString())
            .Map(d => d.Domain, s => s.Domain.ToString());

        config.NewConfig<Project, ProjectDto>()
            .Map(d => d.UniversityName, s => s.University.Name)
            .Map(d => d.MentorName, s => s.Mentor != null ? s.Mentor.FullName : null)
            .Map(d => d.Status, s => s.Status.ToString())
            .Map(d => d.Domain, s => s.Domain.ToString())
            .Map(d => d.Members, s => s.Members.Where(m => m.IsActive)
                .Select(m => new ProjectMemberDto(m.UserId, m.User.FullName, m.Role.ToString(),
                    m.Responsibility, m.User.University != null ? m.User.University.Name : null)).ToList())
            .Map(d => d.Milestones, s => s.Milestones.Adapt<List<ProjectMilestoneDto>>())
            .Map(d => d.OpenRoles, s => s.OpenRoles.Adapt<List<OpenRoleDto>>());

        config.NewConfig<ProjectMilestone, ProjectMilestoneDto>()
            .Map(d => d.Status, s => s.Status.ToString());

        config.NewConfig<OpenRole, OpenRoleDto>();

        config.NewConfig<CollaborationRequest, CollaborationRequestDto>()
            .Map(d => d.ProjectTitle, s => s.Project.Title)
            .Map(d => d.RoleTitle, s => s.OpenRole.RoleTitle)
            .Map(d => d.ApplicantName, s => s.Applicant.FullName)
            .Map(d => d.ApplicantUniversity, s => s.Applicant.University != null ? s.Applicant.University.Name : "Unknown")
            .Map(d => d.Status, s => s.Status.ToString());
    }
}