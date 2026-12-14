# AI Campus Companion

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
Run: docker run --rm -p 80:80 ai-campus-companion

MCP endpoint: http://localhost:80/mcp

## Tech Stack
Python, Docker, GraftCode Gateway, MCP.

## Testing
Successfully integrated with GitHub Copilot Agent through the GraftCode MCP Gateway. The `add_task` and `list_tasks` tools were successfully tested through Copilot Agent, while `complete_task` was successfully tested through the MCP endpoint.

## Limitation
Tasks are stored in memory and reset when the service restarts.
