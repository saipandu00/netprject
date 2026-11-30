# UniProjectHub 🎓

> **An Online Integrated Platform for University & College Student Projects**  
> Built with modern **Clean Architecture**, **ASP.NET Core (.NET 10)**, **Entity Framework Core**, **SignalR**, and a responsive **Black & White Minimalist UI**.

---

## 🌟 Overview

**UniProjectHub** is a centralized academic repository and collaboration platform bridging students, faculty mentors, and academic institutions across universities. It replaces fragmented project submissions with an end-to-end workflow: proposal submission, originality validation, source code archival, cross-college team recruitment, and formal faculty evaluation.

---

## ✨ Key Features

- **🚀 Student Project Submission**: Post academic projects with custom university affiliation, domain tags, tech stack, and abstract descriptions.
- **📦 Source Code Upload & Download**: Direct upload support for project source code archives (`.zip`, `.tar.gz`, `.rar`, `.7z`) up to 100 MB, with integrated GitHub/GitLab repository links.
- **🔍 Algorithmic Similarity & Originality Checker**: Compares newly submitted proposals against existing project abstracts to prevent duplication and encourage novel methodologies.
- **🤝 Cross-College Collaboration Board**: Post open roles (e.g., Frontend Engineer, ML Researcher, IoT Specialist) allowing students across different universities to apply and build multidisciplinary teams.
- **✍️ Role-Based Reviews & Evaluation**:
  - Evaluation and scoring (0–100) are reserved exclusively for **Faculty Mentors** and **Platform Administrators**.
  - Review feed surfaces official faculty evaluations, mentorship notes, and project scores.
- **🏛️ Universal University Support**: Type-in custom university names (e.g., *LPU*, *IIT Bombay*, *VIT*, *NIT Trichy*) with automatic profile generation, domain isolation, and shortcode assignment.
- **⚡ Real-Time Collaboration**: Powered by **SignalR** for real-time project updates and notification broadcasts.
- **🌓 Modern Black & White Aesthetic**: Elegant dark and light modes, typography powered by **Google Poppins**, and mobile-responsive layout.

---

## 🏗️ Architecture & Tech Stack

UniProjectHub follows strict **Clean Architecture** and **CQRS (Command Query Responsibility Segregation)** principles:

```
UniProjectHub/
├── src/
│   ├── UniProjectHub.Domain/          # Core entities, Value Objects, Domain Events, Enums
│   ├── UniProjectHub.Application/     # CQRS Commands & Queries (MediatR), DTOs, FluentValidation
│   ├── UniProjectHub.Infrastructure/  # EF Core DbContext, SQLite/SQL Server, Identity, Repositories, SignalR
│   └── UniProjectHub.API/             # Controllers, Middleware, Serilog, Swagger, Static Files SPA (wwwroot)
├── UniProjectHub.slnx                 # Solution configuration (.NET 10)
└── README.md
```

### Core Technologies
- **Backend Framework**: ASP.NET Core (.NET 10)
- **Data Persistence**: Entity Framework Core (Portable SQLite dual-provider, ready for SQL Server)
- **CQRS & Mediator**: MediatR with pipeline validation behaviors
- **Object Mapping**: Mapster
- **Real-Time Communication**: ASP.NET Core SignalR
- **Authentication & Security**: ASP.NET Core Identity with JWT (JSON Web Tokens) & PBKDF2 Password Hashing
- **Validation**: FluentValidation
- **Frontend**: Single Page Application (HTML5, Tailwind CSS, Lucide Icons, Poppins Typography)
- **API Documentation**: OpenAPI / Swagger UI

---

## 🚀 Getting Started

### Prerequisites
- [.NET 10 SDK](https://dotnet.microsoft.com/download) installed on your machine.
- Git (optional, for cloning).

### 1. Clone or Open the Repository
```bash
git clone https://github.com/saipandu00/UniProjectHub.git
cd netprject
```

### 2. Run the Application
You can run the API directly using the .NET CLI:

```powershell
dotnet run --project src/UniProjectHub.API --urls "http://localhost:5016"
```

The application automatically creates the SQLite database (`UniProjectHub.db`) and seeds baseline universities, users, projects, and faculty evaluations on first launch!

### 3. Open in Browser
- **Web App**: Open [http://localhost:5016](http://localhost:5016)
- **Interactive Swagger Documentation**: Open [http://localhost:5016/swagger](http://localhost:5016/swagger)

---

## 🔑 Demo & Test Accounts

You can test with the pre-seeded platform accounts or register your own:

| Role | Email | Password | Permissions |
| :--- | :--- | :--- | :--- |
| **Super Admin** | `superadmin@uniprojecthub.dev` | `Admin@1234!` | Full system governance, verify colleges, post/evaluate all projects |
| **College Admin** | `admin@iitb.ac.in` | `Admin@1234!` | Institution management & department evaluations |
| **Faculty Mentor** | `priya.sharma@iitb.ac.in` | `Faculty@1234!` | Review proposals, assign scores (0-100), and guide projects |
| **Student** | `arjun.mehta@iitb.ac.in` | `Student@1234!` | Post project proposals, upload code, apply for open roles |

*(You can also click **Sign In / Sign Up** on the top right to register a new Student, Faculty, or Admin account with any custom university name!)*

---

## 📁 Source Code Upload & API Endpoints

### Projects
- `GET /api/v1/projects` — Fetch paginated projects with domain, search, and university filters.
- `GET /api/v1/projects/{id}` — Get detailed project specifications, team members, open roles, and code archives.
- `POST /api/v1/projects` — Submit a new project proposal (Student/Admin/Faculty).
- `POST /api/v1/projects/upload-code` — Upload a source code archive (`.zip`, `.rar`, `.tar.gz`, `.7z`) up to 100 MB.
- `POST /api/v1/projects/{id}/upload-code` — Attach or replace code for an existing project.

### Faculty Evaluations
- `GET /api/v1/projects/{id}/feedback` — Retrieve evaluations and scores for a specific project.
- `POST /api/v1/projects/{id}/feedback` — Submit official faculty review & score *(Faculty & Admin only)*.
- `GET /api/v1/projects/feedback/recent` — Fetch the global academic review feed.

### Collaboration & Roles
- `POST /api/v1/collaboration/requests` — Submit cross-college application for an open role.
- `GET /api/v1/collaboration/my-requests` — Track status of incoming/outgoing collaboration requests.

---

## 🛡️ License

This project is licensed under the [MIT License](LICENSE).
