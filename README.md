# Hermes Multi-Agent Collaboration Demo

A lightweight multi-agent collaboration system built on DeepSeek API, demonstrating the Planner-Executor-Reviewer workflow.

## Project Status

**Alpha / Development Phase**

Currently in local development and verification stage. The core three-role collaboration pipeline (Planner → Executor → Reviewer) has been validated end-to-end.

## Architecture

```
User Task
    ↓
Planner (规划者)  →  Breaks down vague requirements into executable steps
    ↓
Executor (执行者) →  Generates complete, runnable code based on the plan
    ↓
Reviewer (审查者) →  Performs security audit and logic verification
    ↓
Final Output
```

## Features

- **Multi-role collaboration**: Three specialized agents working in sequence
- **Token usage tracking**: Real-time monitoring of prompt/completion/total tokens
- **Modular design**: Easy to extend with additional agents or roles
- **API compatible**: Works with DeepSeek, OpenAI, and any OpenAI-compatible API

## Requirements

```bash
pip install openai
```

## Usage

1. Set your API key in `agent_demo.py`
2. Run:
```bash
python agent_demo.py
```

## Sample Output

The system will sequentially execute:
1. Planner analyzes the task and outputs structured steps
2. Executor generates complete Python code
3. Reviewer audits the code for security and logic issues

Each step includes detailed token consumption statistics.

## Tech Stack

- Python 3.13+
- OpenAI SDK
- DeepSeek API (default)

## Roadmap

- [ ] Implement feedback loop from Reviewer to Executor
- [ ] Add more specialized agent roles
- [ ] Build interactive CLI interface
- [ ] Support for parallel agent execution

## License

MIT
