"""Rebuild Milan Sapkota's Frontend and Full-Stack (Node.js) resumes with ReportLab."""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, ListFlowable, ListItem)

NAVY = HexColor("#1F3864")
BLUE = HexColor("#2E5AAC")
GREY = HexColor("#555555")
TEXT = HexColor("#111111")

S = {
    "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=25, leading=26, textColor=NAVY),
    "sub": ParagraphStyle("sub", fontName="Helvetica", fontSize=11.5, leading=14, textColor=BLUE),
    "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=8.5, leading=11, textColor=GREY),
    "h": ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=11, leading=13, textColor=NAVY),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=8.8, leading=10.7, textColor=TEXT),
    "indent": ParagraphStyle("indent", fontName="Helvetica", fontSize=8.8, leading=10.7, textColor=TEXT, leftIndent=8),
    "rowl": ParagraphStyle("rowl", fontName="Helvetica-Bold", fontSize=8.8, leading=10.6, textColor=TEXT),
    "rowr": ParagraphStyle("rowr", fontName="Helvetica", fontSize=8.8, leading=10.6, textColor=GREY, alignment=2),
}


def section(title):
    return [Spacer(1, 1.5), Paragraph(title, S["h"]),
            HRFlowable(width="100%", thickness=1, color=NAVY, spaceBefore=1, spaceAfter=3)]


def row(left, right, width):
    t = Table([[Paragraph(left, S["rowl"]), Paragraph(right, S["rowr"])]],
              colWidths=[width * 0.72, width * 0.28])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("VALIGN", (0, 0), (-1, -1), "BOTTOM")]))
    return t


def bullets(items):
    return ListFlowable([ListItem(Paragraph(i, S["body"]), leftIndent=12, value="•") for i in items],
                        bulletType="bullet", start="•", leftIndent=12, bulletFontSize=8,
                        bulletOffsetY=-1, spaceAfter=2)


def header(sub, sep):
    contact = sep.join(["+977 9861449329", "sp.milan04@gmail.com", "sapkotamilan.com.np", "Panauti, Kavre, Nepal"])
    return [Paragraph("MILAN SAPKOTA", S["name"]), Spacer(1, 2), Paragraph(sub, S["sub"]),
            Paragraph(contact, S["contact"]), Spacer(1, 2)]


# ------------------------------------------------------------------ Frontend
def frontend(W):
    f = header("Frontend Engineer | React · TypeScript · Component Systems · Performance", " · ")
    f += section("SUMMARY")
    f.append(Paragraph(
        "Frontend engineer with 3.5 years of professional experience building and owning production SaaS products in "
        "<b>React and TypeScript</b>, including a live CRM platform, an AI customer messaging SaaS and a multi-module "
        "salon &amp; spa management SaaS. Specializes in <b>reusable, typed component systems</b> and shared UI patterns "
        "that keep large products consistent as they scale, and in <b>rendering and runtime optimization</b>. Works "
        "closely with backend engineers on API contracts and with design and product on user flows. Has led frontend "
        "delivery on multiple projects, run code reviews, mentored junior developers and teaches the MERN stack "
        "part-time, balancing delivery speed with long-term maintainability.", S["body"]))
    f += section("EXPERIENCE")
    jobs = [
        ("Vrit Technologies — Frontend Web Developer", "May 2026 – Present", [
            "Own end-to-end features for a production <b>SaaS CRM platform</b> (React, TypeScript), from design handoff through release.",
            "Architect <b>reusable, typed components and shared UI patterns</b> that enforce consistency across CRM modules and scale cleanly as new features ship.",
            "Partner with backend engineers to <b>define API data contracts</b> shaped around the UI, and with designers to shape user flows for new features.",
            "<b>Optimize rendering performance and runtime efficiency</b>; troubleshoot production bugs and proactively reduce UX and technical debt."]),
        ("SkillShikshya — MERN Stack Mentor (Part-time)", "May 2026 – Present", [
            "Teach <b>live MERN stack classes</b> covering MongoDB, Express, React and Node.js.",
            "Guide students as they build their own <b>full-stack MERN projects</b>."]),
        ("IT Bridge Nepal — Frontend Web Developer", "Apr 2024 – May 2026", [
            "<b>Led frontend delivery</b> on multiple client projects, coordinating with backend, design and product teams to ship maintainable, production-ready features.",
            "Built SSR and static web applications with <b>Next.js and React</b>, choosing rendering strategies per page to improve load speed and SEO.",
            "<b>Mentored interns and junior developers</b> through code reviews and pairing on React best practices, component design and code quality."]),
        ("IT Bridge Nepal — Frontend Intern", "Jan 2024 – Mar 2024", [
            "Built responsive, interactive UI components and debugged and optimized front-end code across several React projects."]),
    ]
    for left, right, pts in jobs:
        f += [row(left, right, W), bullets(pts)]
    f += section("SELECTED PROJECTS")
    projects = [
        ("Orbit AI (<a href='https://orbitchat.ai/' color='#2E5AAC'>orbitchat.ai</a>) — AI Customer Messaging &amp; CRM SaaS", "Frontend Developer",
         "Multi-tenant SaaS where an AI trained on each business's content answers customers on Instagram, Messenger, "
         "WhatsApp, TikTok and a website widget, with a real-time team inbox and lead CRM (<b>React 19, TypeScript, "
         "TanStack Query, WebSockets</b>). Built the role- and permission-based access layer, a personal KPI dashboard, "
         "and lead follow-ups with reminders and real-time sync across the team, covered by Vitest tests."),
        ("Chairlyo — Salon &amp; Spa Management SaaS", "Frontend Lead",
         "Led the frontend of a multi-module SaaS platform (<b>React, TypeScript, Vite, Tailwind CSS</b>), structuring it "
         "into scalable, modular feature areas, and shaped API integrations with the backend team for authentication, "
         "scheduling, POS and analytics."),
        ("Employee Screening Platform", "Frontend Lead",
         "Built a <b>Next.js + shadcn/ui (Radix UI)</b> platform with role-based access, protected routes, dashboards and "
         "optimized data fetching over Laravel APIs."),
        ("Job Recommendation System", "Frontend Lead",
         "Built a skill-based job matching UI with <b>React, Zustand</b>, Ant Design and Tailwind CSS, integrated with a "
         "Python/Flask ML service."),
        ("Finman — Finance Management App", "Frontend Developer",
         "Built income, expense and budgeting features with React, Ant Design and Bootstrap, plus real-time chat over WebSocket."),
        ("Family Tree Visualization", "Frontend Lead",
         "Developed an interactive, data-heavy family tree with <b>React and D3.js</b>, connected to a .NET + SQL backend "
         "for real-time updates."),
        ("Multi-Tenant SaaS Applicant Tracking System", "Backend Developer",
         "Built REST API modules (Node.js, Express, TypeScript, Prisma, MySQL) with JWT auth and RBAC — hands-on API "
         "experience that informs UX-driven API design."),
    ]
    for left, right, desc in projects:
        f += [row(left, right, W), Paragraph(desc, S["indent"]), Spacer(1, 1)]
    f += section("TECHNICAL SKILLS")
    for k, v in [
        ("Core", "React, TypeScript, JavaScript (ES6+), Next.js (SSR/SSG), HTML5, CSS3"),
        ("Component Systems &amp; UI", "Tailwind CSS, Radix UI, shadcn/ui, Ant Design, Bootstrap, Framer Motion, D3.js, responsive layouts"),
        ("State &amp; Data", "Zustand, TanStack Query, Context API, REST API integration, WebSocket"),
        ("Performance", "Rendering optimization, runtime efficiency, SSR/SSG rendering strategies, SEO"),
        ("Backend Familiarity", "Node.js, Express, Prisma, JWT auth, RBAC, MongoDB, MySQL, PostgreSQL"),
        ("Tools &amp; Practices", "Git, GitHub, Vite, Vitest, Postman, Figma, VS Code · code reviews, mentoring, design handoff"),
    ]:
        f.append(Paragraph(f"<b>{k}:</b> {v}", S["body"]))
    f += section("EDUCATION")
    f.append(row("Tribhuvan University — B.Sc. CSIT", "2020 – 2025", W))
    return f


# ------------------------------------------------------------------ Full-stack / Node.js
def fullstack(W):
    f = header("Full-Stack Developer | Node.js · TypeScript · MERN · PostgreSQL · Docker", " | ")
    f += section("PROFESSIONAL SUMMARY")
    f.append(Paragraph(
        "Software developer with 3.5 years of experience designing, building and maintaining production web applications "
        "with <b>Node.js, Express, TypeScript, JavaScript, MongoDB and PostgreSQL</b>, using <b>Docker</b> for consistent "
        "environments. Builds secure, scalable REST API modules with JWT authentication and role-based access control, "
        "including multi-tenant SaaS architectures, and pairs them with typed React front ends. Takes end-to-end ownership "
        "from design through release, runs code reviews, mentors junior developers, teaches the MERN stack part-time and "
        "works closely with engineers, designers and product stakeholders to troubleshoot issues, improve performance and "
        "refine delivery processes.", S["body"]))
    f += section("CORE SKILLS")
    for k, v in [
        ("Backend &amp; APIs", "Node.js, Express.js, TypeScript, JavaScript (ES6+), RESTful API design, JWT authentication, RBAC, multi-tenant architecture, WebSocket, Prisma ORM"),
        ("Databases", "PostgreSQL, MongoDB, MySQL"),
        ("DevOps", "Docker, Docker Compose"),
        ("Frontend", "React, Next.js (SSR/SSG), TanStack Query, Tailwind CSS, shadcn/ui, Radix UI, Ant Design, Zustand, Context API, D3.js"),
        ("Build &amp; Tooling", "Git, GitHub, Vite, Vitest, Postman, VS Code, Figma"),
        ("Engineering Practices", "Code reviews and mentoring, secure authentication and access control, API data contracts, performance optimisation, production troubleshooting, cross-functional delivery"),
    ]:
        f.append(Paragraph(f"<b>{k}:</b> {v}", S["body"]))
    f += section("WORK EXPERIENCE")
    jobs = [
        ("Vrit Technologies — Front-end Web Developer", "May 2026 – Present", [
            "Own end-to-end delivery of features for a production SaaS CRM platform built with <b>TypeScript and React</b>, from design handoff through release.",
            "Define <b>REST API data contracts</b> with backend engineers and integrate services, keeping front-end and back-end modules aligned as the platform scales.",
            "Architect reusable, strongly typed components and shared patterns that keep CRM modules consistent, maintainable and easy to extend.",
            "Troubleshoot and resolve production issues, optimise rendering and runtime performance, and proactively reduce technical debt."]),
        ("SkillShikshya — MERN Stack Mentor (Part-time)", "May 2026 – Present", [
            "Teach <b>live MERN stack classes</b> covering MongoDB, Express, React and Node.js.",
            "Guide students as they build their own <b>full-stack MERN projects</b>."]),
        ("IT Bridge Nepal — Front-end Web Developer", "Apr 2024 – May 2026", [
            "Led front-end delivery on multiple client projects, collaborating with backend, design and product teams to ship maintainable, production-ready features.",
            "Ran code reviews and pairing sessions, mentoring interns and junior developers on best practices, component design and code quality.",
            "Built server-side rendered and static applications with <b>Next.js and React</b>, improving page speed and SEO."]),
        ("IT Bridge Nepal — Front-end Intern", "Jan 2024 – Mar 2024", [
            "Built responsive UI components and debugged and optimised code across several React projects."]),
    ]
    for left, right, pts in jobs:
        f += [row(left, right, W), bullets(pts)]
    f += section("SELECTED PROJECTS")
    projects = [
        ("Orbit AI (<a href='https://orbitchat.ai/' color='#2E5AAC'>orbitchat.ai</a>) — AI Messaging &amp; CRM SaaS — Front-end Developer", "React · TypeScript · WebSocket", [
            "Multi-tenant SaaS where an AI trained on each business's content answers customers on Instagram, Messenger, WhatsApp, TikTok and a website widget, with a real-time team inbox and lead CRM.",
            "Built <b>role- and permission-based access (RBAC)</b> for pages, actions and data, updated live over WebSocket when an owner changes a user's permissions.",
            "Built lead follow-ups and a personal KPI dashboard on <b>REST and WebSocket APIs</b>, with real-time sync across the team and Vitest tests."]),
        ("Multi-Tenant SaaS Applicant Tracking System — Backend Developer", "Node.js · Prisma · MySQL", [
            "Designed and built REST API modules for job postings, hiring pipelines, interview scheduling and offer management using <b>Node.js, Express, TypeScript, Prisma ORM and MySQL</b>.",
            "Implemented <b>JWT authentication and role-based access control (RBAC)</b> to securely isolate data across tenants.",
            "Worked with the frontend and product teams to shape the API modules around the hiring workflow."]),
        ("Voting App — Online Voting Platform — MERN Lead", "MERN stack", [
            "Built a secure, responsive online voting platform with <b>MongoDB, Express.js, React, Node.js</b> and Tailwind CSS.",
            "Implemented <b>JWT authentication, role-based access control</b>, real-time vote counting and RESTful APIs for elections, candidates, voters and results."]),
        ("Chairlyo — Salon &amp; Spa Management SaaS — Front-end Lead", "TypeScript · React", [
            "Led the front end of a multi-module SaaS platform (React, TypeScript, Vite, Tailwind CSS) with scalable, modular feature areas.",
            "Worked with the <b>Django backend team</b> on secure API integrations for authentication, scheduling, POS and analytics."]),
        ("Finman — Finance Management App — Front-end Developer", "React · WebSocket", [
            "Built income, expense and budgeting features with React, Ant Design and Bootstrap, integrated with secure REST APIs.",
            "Implemented <b>real-time chat over WebSocket</b> for instant communication between users."]),
        ("Employee Screening Platform — Front-end Lead", "Next.js · Laravel APIs", [
            "Built a Next.js + shadcn/ui platform with role-based access, protected routes, dashboards and optimised data fetching.",
            "Integrated <b>Laravel REST APIs</b> for candidate management and screening workflows."]),
        ("Job Recommendation System — Front-end Lead", "React · Python/Flask", [
            "Built a skill-based job matching UI with React, Zustand, Ant Design and Tailwind CSS.",
            "Worked with the <b>Python/Flask ML</b> backend team to integrate and improve the recommendation results."]),
        ("Family Tree Visualization — Front-end Lead", "React · D3.js · .NET", [
            "Developed an interactive, data-heavy family tree with <b>React and D3.js</b>, connected to a <b>.NET + SQL</b> backend for real-time updates and persistent storage."]),
    ]
    for left, right, pts in projects:
        f += [row(left, right, W), bullets(pts)]
    f += section("EDUCATION")
    f.append(row("Tribhuvan University — B.Sc. CSIT (Computer Science &amp; IT)", "2020 – 2025", W))
    return f


def build(path, story_fn):
    margin = 15 * mm
    doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=margin, rightMargin=margin,
                            topMargin=10 * mm, bottomMargin=7 * mm,
                            title="Milan Sapkota — Resume", author="Milan Sapkota")
    doc.build(story_fn(A4[0] - 2 * margin))


if __name__ == "__main__":
    # Default: write straight into assets/ under the names index.html links to.
    import os
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "assets")
    build(os.path.join(out, "Milan_Sapkota_Resume.pdf"), frontend)
    build(os.path.join(out, "Milan_Sapkota_Resume_FullStack.pdf"), fullstack)
    print("Wrote resumes to", os.path.abspath(out))
