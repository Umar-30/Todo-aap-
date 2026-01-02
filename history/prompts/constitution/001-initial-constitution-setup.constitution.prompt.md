---
id: 001
title: Initial Constitution Setup
stage: constitution
date: 2025-12-31
surface: agent
model: claude-opus-4-5-20251101
feature: none
branch: master
user: system
command: /sp.constitution
labels: ["constitution", "project-setup", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - null
---

## Prompt

# Constitution for Evolution of Todo Project

## Project Title
Evolution of Todo — Spec-Driven AI-Native Todo Application

## Project Overview
This project simulates the real-world evolution of software. It starts with a simple script and ends with a Kubernetes-managed, event-driven, AI-powered distributed system. Students act as Product Architects, using AI to build progressively complex software without writing boilerplate code.

## Phase Breakdown

### Phase I: Todo In-Memory Python Console App
- **Objective:** Build a command-line todo application that stores tasks in memory using Claude Code and Spec-Kit Plus.
- **Requirements:**
  - Implement all 5 Basic Level features (Add, Delete, Update, View, Mark Complete)
  - Use spec-driven development with Claude Code and Spec-Kit Plus
  - Follow clean code principles and proper Python project structure

## Technology Stack
- UV
- Python 3.13+
- Claude Code
- Spec-Kit Plus

## Deliverables
1. GitHub repository with:
   - Constitution file
   - specs history folder containing all specification files
   - /src folder with Python source code
   - README.md with setup instructions
   - CLAUDE.md with Claude Code instructions
2. Working console application demonstrating:
   - Adding tasks with title and description
   - Listing all tasks with status indicators
   - Updating task details
   - Deleting tasks by ID
   - Marking tasks as complete/incomplete

## Todo App Feature Progression

### Basic Level (Core Essentials)
1. Add Task – Create new todo items
2. Delete Task – Remove tasks from the list
3. Update Task – Modify existing task details
4. View Task List – Display all tasks
5. Mark as Complete – Toggle task completion status

### Intermediate Level (Organization & Usability)
1. Priorities & Tags/Categories – Assign levels (high/medium/low) or labels (work/home)
2. Search & Filter – Search by keyword; filter by status, priority, or date
3. Sort Tasks – Reorder by due date, priority, or alphabetically

### Advanced Level (Intelligent Features)
1. Recurring Tasks – Auto-reschedule repeating tasks (e.g., "weekly meeting")
2. Due Dates & Time Reminders – Set deadlines with date/time pickers; browser notification

## Response snapshot

Created initial constitution v1.0.0 for "Evolution of Todo" project with 6 core principles:
1. Spec-Driven Development - All features start with specifications
2. Phased Evolution - Progressive complexity from Phase I (in-memory) to Phase III (intelligent)
3. Clean Code First - PEP 8, type hints, single responsibility
4. Test-Driven Verification - Tests required for all features
5. Minimal Viable Implementation - YAGNI principle enforced
6. In-Memory First (Phase I) - No persistence in initial phase

Includes Technology Stack (Python 3.13+, UV, Claude Code, Spec-Kit Plus), Development Workflow, and Governance sections.

## Outcome

- Impact: Established project governance and development standards
- Tests: N/A (documentation only)
- Files: .specify/memory/constitution.md created
- Next prompts: /sp.specify to create first feature spec for Basic Level features
- Reflection: Constitution provides clear phased approach matching user's evolution goals

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): standard constitution template
- Next experiment (smallest change to try): Validate constitution principles during first feature implementation
