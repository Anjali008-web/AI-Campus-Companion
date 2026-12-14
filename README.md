# AI Campus Companion

**Track:** PS11 – AI Agents & MCP
**Project:** AI Campus Companion

AI Campus Companion is a lightweight, Python-based academic task management service that allows students to manage their academic tasks through AI agents using the Model Context Protocol (MCP).

## Problem Statement

Students often need a simple way to organise academic responsibilities, track deadlines, and monitor task completion. AI Campus Companion provides an MCP-enabled task management service that allows AI agents to interact with academic tasks through natural language.

## Features

- Add academic tasks with titles and due dates.
- List all existing tasks.
- Mark tasks as completed.
- Expose Python methods as MCP tools using GraftCode Gateway.
- Interact with task management tools through GitHub Copilot Agent.

## Architecture

`Python Task Service → GraftCode Gateway → MCP Endpoint → AI Agent`

## Technology Stack

- Python
- Model Context Protocol (MCP)
- GraftCode Gateway
- Docker
- GitHub Copilot Agent

## MCP Tools

| Tool | Description |
|---|---|
| `add_task` | Creates a task with a title and due date. |
| `list_tasks` | Returns all stored tasks. |
| `complete_task` | Marks a task as completed using its task ID. |

## Project Structure

```text
AI-Campus-Companion/
├── backend/
│   ├── campus_tasks.py
│   └── pyproject.toml
├── .github/
│   ├── copilot-instructions.md
│   └── instructions/
├── .vscode/
│   └── mcp.json
├── .gitignore
├── Dockerfile
└── README.md
```

## Local Setup

### Prerequisites

- Docker Desktop
- Git
- Visual Studio Code
- GitHub Copilot extension (for AI agent integration)

### 1. Clone the repository

```bash
git clone https://github.com/Anjali008-web/AI-Campus-Companion.git
cd AI-Campus-Companion
```

### 2. Build the Docker image

```bash
docker build -t ai-campus-companion .
```

### 3. Run the Gateway

```bash
docker run --rm -p 80:80 --env-file .env ai-campus-companion
```

The MCP endpoint is available at:

`http://localhost:80/mcp`

### Environment Setup

1. Create a GraftCode project in the GraftCode Portal.
2. Generate a Project Key.
3. Create a `.env` file in the project root.
4. Add `GC_PROJECT_KEY=YOUR_GRAFTCODE_PROJECT_KEY` to it.
5. Never commit your `.env` file to Git.
## GraftCode Integration

The project uses GraftCode Gateway to expose Python class methods as MCP-compatible tools.

1. The Python `CampusTasks` class contains the task management methods.
2. GraftCode Gateway loads the Python module.
3. The Gateway discovers the available methods and exposes them through the MCP endpoint.
4. An AI agent can connect to the endpoint and invoke the tools.

### GitHub Copilot Integration

The repository includes the MCP configuration in `.vscode/mcp.json`.

The configuration connects GitHub Copilot Agent to:

`http://localhost:80/mcp`

After starting the Docker container:

1. Open the project in Visual Studio Code.
2. Open GitHub Copilot Chat.
3. Select Agent mode.
4. Start the `aiCampusCompanion` MCP server if prompted.
5. Allow the MCP tool calls when requested.

## Testing

The following tests were successfully performed:

- Successfully built and ran the Docker image.
- Verified that GraftCode Gateway discovered three MCP tools.
- Successfully tested `add_task` and `list_tasks` through GitHub Copilot Agent.
- Successfully tested `complete_task` through the MCP endpoint.

## Current Limitation

Tasks are currently stored in memory and reset when the service restarts.

## Future Scope

- Persistent task storage using a database.
- Task reminders and deadline notifications.
- Academic schedule integration.
- Additional student productivity features.

## Repository

[GitHub – AI Campus Companion](https://github.com/Anjali008-web/AI-Campus-Companion)

AI Campus Companion

A lightweight campus task-management service built using Python and Model Context Protocol (MCP).

## Problem
Students need a simple way to organise academic tasks and track completion.

## Features
- Add tasks with titles and due dates.
- List all tasks.
- Mark tasks as completed.
- Expose functions as MCP tools through GraftCode Gateway.

## Architecture
Python Task Service -> GraftCode Gateway -> MCP Client

## MCP Tools
- add_task: Creates a task.
- list_tasks: Lists all tasks.
- complete_task: Marks a task as completed.

## Run with Docker
Build: docker build -t ai-campus-companion .
Run: docker run --rm -p 80:80 --env-file .env ai-campus-companion

MCP endpoint: http://localhost:80/mcp

## Tech Stack
Python, Docker, GraftCode Gateway, MCP.

## Testing
Successfully integrated with GitHub Copilot Agent through the GraftCode MCP Gateway. The `add_task` and `list_tasks` tools were successfully tested through Copilot Agent, while `complete_task` was successfully tested through the MCP endpoint.

## Limitation
Tasks are stored in memory and reset when the service restarts.
