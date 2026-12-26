# MetodButorina — the Butorin Method

**From intention to verified outcome.** Oleg Butorin's Agent Skill for clarifying the real problem, selecting a practical route, coordinating capable workers, and verifying the result.

[Русский README](../README.md) · [Skill](../.agents/skills/butorin-method/SKILL.md) · [Behavioral test protocol](../tests/butorin_method/protocol.md)

The director must recommend a decision and next action, not outsource the burden of synthesis to the user. Simple work takes the shortest verified path. Complex work adds independent model families, source-grounded research, cross-critique, quota-aware delegation, recovery without duplicates, and an observable acceptance test.

Copy the `butorin-method` folder under `.agents/skills/` into your compatible agent's user skills directory, preserving existing customizations. In a fresh context, invoke `$butorin-method` or ask to use the Butorin Method. Ask the agent to verify the loaded version. T3 and Codex CLI were tested; Hermes and other harnesses are not yet verified. The current skill text is Russian and can be used with an agent that understands Russian.

Run `python3 -B tests/test_butorin_method.py` (Python 3.10+). The offline tests validate acceptance logic and fixtures, not universal agent behavior.

Inspired by [T3 PStack](https://github.com/pmwoz/t3-pstack), [Chase AI Council](https://github.com/chaseai-yt/council), and related work [LLM Council](https://github.com/karpathy/llm-council). This repository contains our methodology, not copies of their repositories.
