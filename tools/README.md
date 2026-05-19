# Tools Registry

This folder stores reusable local tools created by Boss.

## Rule

Before creating a new tool, Boss must inspect:

```text
tools/registry.json
```

If an existing tool is similar, Boss should extend or merge it instead of creating a duplicate.

## Folder Convention

```text
tools/
├── registry.json
├── extractors/
│   └── <source>-<purpose>/
│       ├── README.md
│       └── <tool-file>
└── generators/
    └── <domain>-<purpose>/
        ├── README.md
        └── <tool-file>
```

Use kebab-case names.

## Registry Entry Shape

```json
{
  "id": "extract-confluence-ba",
  "kind": "extractor",
  "path": "tools/extractors/confluence-ba",
  "purpose": "Extract BA acceptance criteria from Confluence pages.",
  "inputs": ["confluence_page_id"],
  "outputs": ["context_packet"],
  "merge_policy": "extend existing tool when another Confluence BA extractor is needed"
}
```

