# Developer manual

## Add an agent
1. Create `agents/my_agent.py` subclassing `BaseAgent`; set `agent_id`, `role`, `responsibilities`, `output_schema`.
2. Implement `execute(task, deps) -> (structured_output, evidence, validation_results)`. `deps` maps dependency
   task keys to their approved outputs. Use `self.ask_json(tag, prompt, schema, context)` for LLM calls.
3. Register it in `agents/__init__.py` and add `(key, Class, [deps])` to `orchestrator/workflow.py` plus a description.
4. Raise `PipelineError` subclasses to control retries (`retryable`).
5. If using the mock provider, add a handler for your `tag` in `providers/mock_provider.py`.
6. Add tests.

## Add a provider
Subclass `LLMProvider`, implement `complete(LLMRequest) -> LLMResponse`, set `external = True` if data leaves
the machine, and register it in `providers/__init__.py:create_provider`. Raise `ProviderTransientError` for
retryable failures and `ProviderConfigError` for bad configuration.

## Add a safety rule
Edit `validators/safety_patterns.py` (`TEXT_RULES` for phrases, `check_chapter_structure` for structure) and
add a test in `tests/test_validators.py`.

## Add sources
Add entries to `research/source_registry.json` only from real sources, with `status: "unverified"` until a
human has checked the exact provision and URL.

## Replacing the stdlib schema layer with Pydantic
All validation passes through `schemas/validation.py::validate_against` and the dataclasses in
`schemas/models.py`. Replace those two modules; agents only use `validate_against`/`parse_llm_json`.

## Conventions
Pure-stdlib + Jinja2; no timestamps in generated documents (determinism); every manager decision goes to the
`events` table; keep agents free of provider-specific code.
