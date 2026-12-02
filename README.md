# Agentic AI & Automation with Google ADK

## Overview

This repository demonstrates practical implementations of Agentic AI using Google's Agent Development Kit (ADK), Python, and LiteLLM. It explores AI agent development, tool integration, multi-agent orchestration, state management, and intelligent workflow automation.

The project focuses on building modular and reusable AI agents capable of executing tasks, coordinating workflows, maintaining context, and interacting with external tools.

## Key Features

- LLM-powered AI agent development
- Function calling and tool integration
- Multi-model integration using LiteLLM
- Structured output generation
- Session and state management
- Persistent storage
- Multi-agent orchestration and delegation
- Agent and tool callbacks
- Sequential, parallel, and iterative workflows
- Agent-based system monitoring

## Project Structure

| Module | Description |
|---|---|
| 1-basic-agent | Basic LLM-powered conversational agent |
| 2-tool-agent | Agent with function calling and tool integration |
| 3-litellm-agent | Multi-model integration using LiteLLM |
| 4-structured-outputs | Structured response generation |
| 5-sessions-and-state | Session management and contextual state |
| 6-persistent-storage | Persistent agent state and storage |
| 7-multi-agent | Multi-agent coordination and task delegation |
| 8-stateful-multi-agent | State management across multiple agents |
| 9-callbacks | Agent lifecycle and tool execution callbacks |
| 10-sequential-agent | Sequential agent workflow orchestration |
| 11-parallel-agent | Parallel execution for system monitoring |
| 12-loop-agent | Iterative agent workflows and response refinement |

## Featured Implementations

### Multi-Agent Orchestration

Explores coordination between specialized agents, task delegation, and shared context to accomplish multi-step workflows.

### System Monitoring Agent

Demonstrates the parallel agent execution pattern applied to system monitoring workflows, exploring how independent monitoring tasks can be coordinated through an agent-based architecture.

### Sequential and Loop Agents

Demonstrates structured task execution, workflow dependencies, iterative processing, and response refinement.

### Tool Integration and Callbacks

Explores how AI agents interact with external functions and how callbacks can be used to manage agent behavior throughout the execution lifecycle.

## Technology Stack

- Python
- Google Agent Development Kit (ADK)
- LiteLLM
- Large Language Models (LLMs)
- Multi-Agent Systems
- Git and GitHub

## Getting Started

### Clone the repository

    git clone https://github.com/Satwikkumart/agent-development-kit.git
    cd agent-development-kit

### Create a virtual environment

    python -m venv .venv
    source .venv/bin/activate

### Install dependencies

    pip install -r requirements.txt

### Configure environment variables

Configure the required model provider credentials using environment variables. Never commit API keys or credentials to the repository.

### Run an agent

Navigate to the directory containing the desired agent implementation and launch the ADK development interface:

    adk web

## Engineering Concepts

- Agentic AI design patterns
- Modular software development
- Intelligent workflow automation
- Multi-agent communication
- Context and state management
- Extensible tool integration
- Agent execution lifecycle management

## Future Enhancements

- Infrastructure troubleshooting and automated incident triage
- Retrieval-Augmented Generation (RAG)
- Model Context Protocol (MCP) integration
- Agent evaluation and observability
- Automated testing and CI/CD
- Containerized deployment

## License

This project is licensed under the MIT License.
