---
name: run-skill-generator
description: Teaches /run and /verify how to build and launch the project — records a per-project launch recipe at .claude/skills/run-<name>/. Requires v2.1.145
---
# Run Skill Generator

Teaches `/run` and `/verify` how to build and launch the project.

## Task

Create a per-project launch recipe that teaches Claude Code how to build and run the project's application using `/run` and `/verify` commands.

## Instructions

### 1. Create Launch Recipe Directory

Create a directory at `.claude/skills/run-<project-name>/` where `<project-name>` is the name of your project. This directory contains the launch recipe that `/run` and `/verify` will use.

### 2. Record Build Commands

Inside the launch recipe directory, document the commands needed to build and run the project:

```markdown
# Build Command

The command to build the project, e.g.:
- `Bash(npm run build)` for Node.js projects
- `Bash(cargo build)` for Rust projects
- `Bash(go build ./...)` for Go projects

### 3. Record Run Command

Document the command to run the application:
- `Bash(npm run dev)` for development mode
- `Bash(npm start)` for production mode
- `Bash(python -m uvicorn main:app)` for FastAPI projects

### 4. Record Verify Command

Document the command to verify the application works:
- `Bash(npm test)` for test suites
- `Bash(cargo test)` for Rust tests
- `Bash(go test ./...)` for Go tests

### 5. Example Recipe Structure

`.claude/skills/run-myproject/SKILL.md`:
```yaml
---
name: run-skill-generator
description: Teaches /run and /verify how to build and launch the project
---
```

## Usage

When using `/run` or `/verify`, Claude Code will consult the launch recipe in `.claude/skills/run-<project-name>/` to understand how to build, run, and verify your project.

This skill is particularly useful for new team members or when switching between projects, as it provides consistent guidance on the project's build and run commands.