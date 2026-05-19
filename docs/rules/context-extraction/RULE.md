# Context Extraction Rule

- Boss may create local extraction tools to reduce repeated Jira, Figma, Confluence, GitLab, or codebase reads.
- Reusable extraction tools must live under `tools/` and be registered in `tools/registry.json`.
- Before creating a new extraction tool, Boss must check whether a similar tool exists and merge/extend it when possible.
- Extraction tools should produce small, versioned context packets for Boss and delegation packets.
- Use extraction tools when the same source needs to be queried repeatedly, filtered, normalized, or compared.
- Do not replace the source of truth. Extraction output is a cache or summary that must cite source ids, timestamps, or file paths when possible.
- Refresh extracted context when source ids, timestamps, branches, or design frames change.
- Never bypass department MCP for internal role execution. Extracted context feeds Boss and department MCP assignments.
