# Maha OS: Agentic Cognitive Defense Grid & MCP Gateway

Maha OS is a biological steward and cognitive defense grid designed to protect users from algorithmic extraction and dopamine fatigue. 

This SDK allows developers to integrate the **Maha OS Model Context Protocol (MCP)** into their own AI agents. By connecting to this gateway, your AI can read a user's live biometric telemetry (Decision Velocity, HRV, Systemic Readiness) and autonomously trigger hardware-level circuit breakers (like dimming the screen) when cognitive degradation is detected.

## Theoretical Architecture
Read the underlying biological and psychological framework driving the Maha OS ecosystem:
[The Architecture of Attention: Combating Cognitive Atrophy Through Sovereign Edge Compute](./The_Architecture_of_Attention_Whitepaper.pdf)

## The Empty Prompt Problem
Current LLMs operate blind to the user's physical state. If a user is experiencing dopamine fatigue, context-switching, or screen exhaustion, standard AI tools will continue to feed them high-density information, exacerbating the decline. 

Maha OS solves this by acting as a Sovereign Biological Ledger.

## How it Works
1. **The Android Ecosystem:** The user runs the Maha OS mobile application to maintain their digital firewall and track metabolic baselines.
2. **The MCP Gateway (`mcp-server.ts`):** A secure Node.js tunnel that broadcasts the user's state.
3. **The Agentic Steward (`maha_agent.py`):** An AI interceptor that monitors linguistic fatigue and triggers interventions.

## Quick Start for AI Developers
To make your custom AI health-aware, connect to the Maha OS SSE endpoint:
`https://mcp.maha-os.com/mcp/sse`

When the agent detects Biological Instability (RHR > 80, HRV < 40), it can call the `trigger_circuit_breaker` tool to physically intervene and protect the user.

## The Empty Prompt Problem
Current LLMs operate blind to the user's physical state. If a user is experiencing dopamine fatigue, context-switching, or screen exhaustion, standard AI tools will continue to feed them high-density information, exacerbating the decline. 

Maha OS solves this by acting as a Sovereign Biological Ledger.

## How it Works
1. **The Android Ecosystem:** The user runs the Maha OS mobile application to maintain their digital firewall and track metabolic baselines.
2. **The MCP Gateway (`mcp-server.ts`):** A secure Node.js tunnel that broadcasts the user's state.
3. **The Agentic Steward (`maha_agent.py`):** An AI interceptor that monitors linguistic fatigue and triggers interventions.

## Quick Start for AI Developers
To make your custom AI health-aware, connect to the Maha OS SSE endpoint:
`https://mcp.maha-os.com/mcp/sse`

When the agent detects Biological Instability (RHR > 80, HRV < 40), it can call the `trigger_circuit_breaker` tool to physically intervene and protect the user.