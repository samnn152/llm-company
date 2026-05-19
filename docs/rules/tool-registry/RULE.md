# Tool Registry Rule

- Boss must store reusable local extraction, cache, and generation tools under `tools/`.
- Boss must register each reusable tool in `tools/registry.json`.
- Before creating a new tool, Boss must inspect the registry and existing tool folders.
- If two tools are similar, Boss should merge or extend the existing tool instead of creating a duplicate.
- Tool entries must include id, kind, path, purpose, inputs, outputs, and merge policy.
- One-off commands do not need registry entries unless they are likely to be reused.
- Tool registry optimization must not bypass department MCP for internal role execution.

