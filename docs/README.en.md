# МетодБуторина · The Butorin Method

**What survives a crash after an app says “accepted”?** In [trial B11](../tests/butorin_method/source_b.txt), the answer was zero jobs. This Russian-language skill asks an AI agent to clarify the goal, choose a practical approach and verify the outcome. Simple requests take a short path.

[Русский](../README.md) · [Release v0.7.4](https://github.com/blombersoft-lab/MetodButorina/releases/tag/v0.7.4) · [Read the skill](../.agents/skills/butorin-method/SKILL.md) · [Examples in Russian](../examples/README.md)

## Try it in Codex CLI

Review the instructions first. On macOS or Linux with curl and shasum, run this block. It stops if the checksum fails or the target directory exists. Move any previous copy outside the skills folder first and keep it for rollback.

```sh
(
  set -eu
  tmp=$(mktemp -d)
  cd "$tmp"
  curl -fL https://github.com/blombersoft-lab/MetodButorina/releases/download/v0.7.4/SKILL.md -o SKILL.md
  echo '17d22a7110e0b6a3ecbad1d04d839dc1c5d906686a06b8923dc0736a9df661c0  SKILL.md' | shasum -a 256 -c -
  dest="$HOME/.agents/skills/butorin-method"
  mkdir -p "$HOME/.agents/skills"
  mkdir "$dest"
  cp SKILL.md "$dest/SKILL.md"
  cmp SKILL.md "$dest/SKILL.md"
  echo "$dest/SKILL.md"
)
```

Start a new chat outside this repository. Ask the agent to read `$butorin-method`, report its path, version (0.7.4) and SHA-256, then compare them with the command above. Restart the client if needed.

> $butorin-method I want a watch app. First find out what I need it for.

Expect one question about the goal or whether an app is essential. For 17 × 23, expect 391 without an interview. To uninstall, move the new folder out of the skills directory and restore your backup if applicable.

| Environment | Evidence for this release |
|---|---|
| T3 Code | User skill loading and selected behavior checks. Providers and permissions vary. |
| Codex CLI | Loading and offline checks. Cross-provider delegation unverified. One response omitted a fallback. |
| Hermes | Installation and invocation unverified. |

Run `python3 -B tests/test_butorin_method.py` from the repository root with Python 3.10+. Ten offline checks test rules and fixtures. See the [live protocol](../tests/butorin_method/protocol.md) for separate agent tests.

© 2026 Oleg Butorin. Released under the [MIT License](../LICENSE), including v0.7.4. [Inspiration and attribution](sources.md) · [Changes](../CHANGELOG.md) · [Contributing](../CONTRIBUTING.md)
