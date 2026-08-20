# ChatGPT / Codex plugin packaging

This repository remains a skills-only plugin. The native OpenAI package entry point is:

- `.codex-plugin/plugin.json`
- `skills/marketing-os/SKILL.md`
- `skills/marketing-os/references/`

The existing `.claude-plugin/` files are retained for cross-host compatibility. No MCP server, app mapping, lifecycle hooks, credentials, or live campaign mutations are introduced by this package.

## Validate locally

```bash
python -m unittest discover -s tests -p 'test_*.py'
```

The tests verify the native manifest, skills-only boundary, compatibility files, repo marketplace wiring, route/reference integrity, and the machine-readable activation fixture.

## Activation acceptance

`tests/chatgpt-activation-cases.json` contains positive and negative prompts for clean-environment testing. These are conformance fixtures, not proof that ChatGPT runtime activation has been exercised.

## Local marketplace

ChatGPT desktop can read `.agents/plugins/marketplace.json`. The repository marketplace points at the repository root, where `.codex-plugin/plugin.json` identifies the plugin.

For a Git-backed authoring source, pin the branch or commit being tested rather than silently following a moving branch.
