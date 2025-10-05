# AGENTS.md

## Agent Role & Scope
This AGENTS.md guides the GitHub Copilot coding agent in this voice AI project built with Pipecat.  
The agent **may** propose pull requests (PRs) that add features, fix bugs, or refactor existing code, **but must not** modify sensitive configurations or core business policies without human review.

## Project Structure (for agent awareness)
- `stt/` — speech-to-text adapters and interfaces  
- `tts/` — text-to-speech adapters  
- `flows/` — Pipecat Flow/handler logic (intents, decision trees)  
- `knowledge/` — knowledge base, retrieval, RAG modules  
- `transport/` — WebRTC / telephony / client interface  
- `tests/` — unit & integration tests  
- `docs/` — architecture, eval plans, agent behavior docs  

When generating changes, the agent should follow this modular structure and not mix logic across modules without justification.

## Coding & Style Conventions
- Use Python ≥ 3.10, type hints on all public APIs  
- Use snake_case for functions, PascalCase for classes  
- All modules must include docstrings (Google or NumPy style)  
- Error handling: adopt the `Result` or exception pattern consistently  
- For external API calls (STT, TTS, DB), always wrap in adapter classes and include retry/backoff  

## Testing & CI Requirements
- Every PR must include unit tests covering the new or changed logic (coverage ≥ 80% for new code)  
- Integration tests against stubbed STT / TTS or a mock Pipecat client  
- Run `pytest --cov` and `flake8` as part of CI  
- No PR may merge unless CI passes all tests, style checks, and type checks  

## Pull Request & Commit Guidelines
- Commit message prefix: `[voice-agent] <short summary>`  
- PR title should reflect the feature and module: e.g. `[flows] add refund_intent handler`  
- PR body should include:  
  1. Problem being solved  
  2. Summary of the change  
  3. How tested (unit, integration)  
  4. Rollout / backward compatibility notes (if any)  
- Changes should be limited to one logical concern per PR  

## Safety & Guardrails
- **Never** commit API keys or secrets  
- **Never** change infrastructure (e.g. Docker configs, Terraform) without direct human oversight  
- Major architectural refactors require a design doc and human approval  
- The agent should not guess or hallucinate domain logic — operations touching orders, payments, etc., must be backed by known policies or stub functions  

## Agentic Coding Instructions

- Use Pipecat as the orchestration framework for voice AI flows and agent logic.
- For speech-to-text (STT), use Deepgram as the default provider. Make STT adapters modular so switching to other providers (e.g., OpenAI Whisper) is easy.
- For large language model (LLM) inference, default to Gemini or OpenAI. Design the LLM adapter so the model can be swapped via configuration.
- For text-to-speech (TTS), use Cartesia as the default provider. TTS adapters should support easy switching to alternatives.
- Inventory checking should use a JSON-based inventory list for retrieval-augmented generation (RAG). Plan to expose this via a FastAPI endpoint for real-time queries.
- Use Twilio for telephony integration. Set up an inbound number for development and testing. Telephony adapters should be modular for future provider changes.
- Deployment target is open: Modal is preferred, but AWS is also acceptable. Keep infrastructure code flexible for either option.
- All adapters (STT, TTS, LLM, telephony) must include retry and backoff logic for external API calls.
- Follow the project’s modular structure: keep STT, TTS, flows, knowledge, transport, and tests in their respective directories.
- Document all agent flows and adapters with clear docstrings and usage examples in the `docs/` directory.
- Ensure all configuration (API keys, endpoints, model selection) is managed via environment variables or config files, never hardcoded.
- Write unit and integration tests for all adapters and flows, using stubs/mocks for external services.
- All code must be compatible with Python ≥ 3.10 and follow the style conventions in this file.
- When adding new agent capabilities, update this file and the relevant module’s README or docs.

## Local Overrides / Subdirectory Behavior
If an `AGENTS.md` is placed under a subdirectory (e.g. `flows/AGENTS.md`), it overrides or augments these instructions specifically for that directory’s context.

