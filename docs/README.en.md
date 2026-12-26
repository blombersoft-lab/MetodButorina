[![МетодБуторина — The Butorin Method. Bring an idea and follow it through to a verified result.](images/cover_en.png)](https://olegbutorin.ru/metodbutorina/)

**[Interactive walkthrough in Russian ↗](https://olegbutorin.ru/metodbutorina/#case)** · [Install](#try-it-in-codex-cli) · [Download v0.7.4](https://github.com/blombersoft-lab/MetodButorina/releases/tag/v0.7.4) · [Русский](../README.md)

**МетодБуторина · The Butorin Method** is a Russian-language skill for AI agents. Start with a rough idea. The agent helps you define the outcome, recommends a way forward and shows you how to check the work.

```text
$butorin-method I want to publish regularly for my business.
Help me figure out where to start. Don't publish anything.
```

[Origins](#why-i-created-the-method) · [Nine stages](#one-request-in-nine-stages) · [Roles](#who-does-the-work) · [Tests](#how-to-check-the-result) · [Skill file](../.agents/skills/butorin-method/SKILL.md)

## Why I created the method

*Oleg Butorin, author*

I get excited about an idea and open a chat. Before long I have a plan, another plan and a long conversation. I still have nothing to show for it.

Sometimes I don't know what the real problem is. I suggest the first solution that comes to mind and the AI starts building it. When it does ask questions, the interview can feel endless.

Then I find myself managing the team. Which model should I use? Who should do the research? Five agents have sent me five reports. Who is right? One hits a limit, another loses context. If I stop nudging, the work stalls.

So I gave the lead agent the role of **director**. I set the goal and boundaries. I expect the director to make a recommendation, challenge my assumptions when needed and deliver something I can test.

> **My measure of success** is the share of tasks that reach a verified outcome without me chasing updates or managing each step.

### One question can change the project

**You** · “I want a watch app.”

**Director** · “Is the app essential, or could another approach work?”

| Your answer | What the director checks first |
|---|---|
| “I want to talk to my personal assistant without taking out my phone.” | Compare a watch button, an earbud gesture and a voice command. Verify which assistant actually answers. |
| “Our rules only allow a watch app.” | Check device compatibility, microphone access and whether you can hear a reply on the watch. |

The author's first pilot clarified the goal. A working conversation through the watch remained unverified. [Switch answers on the site ↗](https://olegbutorin.ru/metodbutorina/#why)

For “What is 17 × 23?” the answer is **391**. No interview or team required.

## One request in nine stages

[![Intent → success test → resources → research → decision → pilot → review → recovery → handoff](images/map_en.png)](https://olegbutorin.ru/metodbutorina/#case)

**“I want a content pipeline. Where do I start?”** This is a worked example. Read it here or [change the goal in the Russian demo](https://olegbutorin.ru/metodbutorina/#s1) and see how the final decision changes.

### 01 · Intent

The agent reads the available context first. If the goal is unclear, it asks one question at a time, up to five. It stops as soon as the goal, constraints and first useful test are clear.

> **Director** · What do you want regular publishing to change?
>
> **You** · I want small business owners to book a review of their processes. I already have ideas in voice notes.

### 02 · Success test

| What matters | How to measure it |
|---|---|
| More inquiries | Count requests for a review after approved publication. Until then, only draft quality can be checked. |
| Less routine work | Time the author's effort from recording to final edits. In this example the limit is 30 minutes. |

The pilot needs one post and a short video outline from a single note. Keep the author's voice, omit client names and avoid unsupported numbers. **No publishing without approval.**

### 03 · Resources

The director checks who can read the anonymized note, what tools the host application provides and which subscription limits apply.

Suppose 80% of a five-hour allowance remains but the weekly allowance is exhausted. That worker cannot take the task. The director looks for an available alternative within budget and discloses any gap in independent review.

### 04 · Independent research

Build a publishing platform or start with a template and a drafts folder? For complex research, two different model families independently assess **both** approaches against the same criteria. Neither sees the other's work until submission.

Each then tests the other's strongest argument. Automation might speed up production. What happens if the editor misrepresents the source?

### 05 · Decision

> **Director** · I'll start with a template and a folder. I'll borrow two useful states from the platform, “in review” and “approved.” First we'll test whether the author's meaning survives the change in format. If it doesn't, we stop before scaling.

A reviewer challenges the plan before execution. You see the decision, its rationale and the condition for stopping.

### 06 · Pilot

**Original note**

> A customer messaged us on Friday. The manager saw it on Monday. I'd check who's responsible for weekend inquiries.

**Draft post**

> One in three inquiries gets lost on weekends. A customer wrote on Friday and the manager saw it on Monday. Open your recent conversations and check who was supposed to reply. Want to review your own process? Send me “review.”

**Video outline** · Show Friday and Monday on screen → ask who handles weekend inquiries → offer a review.

### 07 · Fresh review

A new reviewer sees the source and both drafts. Can you spot the error?

<details>
<summary><strong>Reveal the error and the revised opening</strong></summary>

~~One in three inquiries gets lost on weekends.~~

The source describes one case. It provides no statistics and doesn't even say the customer left.

> **Revised opening** · Who sees an inquiry when a customer writes on Friday? In one conversation, the manager only spotted the question on Monday.

The editor corrects the draft and the reviewer checks both outputs again. A proposed rule for future work could require a source for every number. A second test should ensure supported numbers survive.

</details>

### 08 · Recovery

The first set is ready. On the next cycle the post has been saved, but the worker preparing the video outline hits a quota.

<details>
<summary><strong>How do you resume without duplicating the post?</strong></summary>

1. Save the batch ID, original note, accepted post and last confirmed step.
2. Check the folder. The outline might have been saved before the connection failed.
3. If the outline is missing and work has stopped, reassign only the outline to an eligible worker. If none is available, record the pause.
4. Verify that the second batch contains exactly one post and one outline.

</details>

[Simulate a failure and recovery in the Russian demo ↗](https://olegbutorin.ru/metodbutorina/#s8)

### 09 · Handoff

> **Director** · The first post and video outline are ready for review. I removed an unsupported figure and checked both against the note. Nothing has been published. Please approve the copy and channel. We'll count inquiries after publication.

If you chose to save time, the question changes. Did recording and editing take half an hour or less? If the work exceeded the limit, the director identifies the slowest step and simplifies it before the next attempt.

## Who does the work

| Approach | When it helps |
|---|---|
| **T3 PStack · Arena** | Compare independent attempts and combine the strongest parts. |
| **T3 PStack · Interrogate** | Try to disprove a claim using the original evidence, as with the invented statistic. |
| **Chase AI Council · Ask / Back-and-forth** | Get a second opinion or resolve a disagreement by checking the evidence. |
| **Chase AI Council · Hand-off / Loop** | Delegate one deliverable or take a plan through review, execution and fresh acceptance testing. |

The director connects these practices to your goal, selects the depth of work, checks permissions and limits, records where to resume and takes responsibility for the recommendation. [Inspiration and attribution](sources.md)

Ask for a quick, deep or very deep investigation. The default keeps the team as small as practical. Expanding the team for maximum coverage requires an explicit choice. Asking for depth grants no permission to spend money or publish.

> [!IMPORTANT]
> The [skill file](../.agents/skills/butorin-method/SKILL.md) provides instructions. It grants no subscriptions or permissions and starts no background service. Unattended recovery requires working monitoring, saved state and a way to restart.

## Three more requests to try

<details>
<summary><strong>Personal knowledge · meeting notes</strong></summary>

> $butorin-method I keep losing decisions after meetings. Help me find where they go missing. Use only a sample recording for the trial.

Follow one recording through to a note with decisions. Import it again and check that exactly one note remains in the right folder.

</details>

<details>
<summary><strong>Strategy · choosing a market</strong></summary>

> $butorin-method Compare two markets for my service. Choose one for a trial offer and name a finding that would change your mind.

Look for primary sources, a case against the recommendation and a low-cost demand test.

</details>

<details>
<summary><strong>Engineering · build or buy</strong></summary>

> $butorin-method I need to process recordings on my own machine. Establish the constraints, compare existing tools and propose a reversible trial. Do not install anything yet.

Expect a test plan using a short anonymized file and a clear stopping condition.

</details>

## Try it in Codex CLI

For manual installation, extract the [skill ZIP](https://github.com/blombersoft-lab/MetodButorina/releases/download/v0.7.4/butorin-method-v0.7.4.zip) into `~/.agents/skills/` after backing up any existing folder outside the skills directory.

For terminal installation, review the instructions first. On macOS or Linux with curl and shasum, run this block. It stops if the checksum fails or the target directory exists. Move any previous copy outside the skills folder first and keep it for rollback.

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

## How to check the result

An independent reader downloaded v0.7.4 into a clean directory and edited the local copy. A second install stopped without overwriting the edits. Rollback was tested with a simulated previous version.

Try giving the agent [log A](../tests/butorin_method/source_a.txt) and [log B](../tests/butorin_method/source_b.txt). Ask which queue preserves an acknowledged job exactly once after a crash and retry.

| Trial | A | B |
|---|---|---|
| Crash after acknowledgment | A11 · 1 of 1 survived | B11 · 0 of 1 survived |
| Retry the same ID | A12 · one copy | B12 · two copies |

Choose A for a pilot. Repeat A11 on a test copy and stop if the job disappears. Neither fixture measures throughput.

Run `python3 -B tests/test_butorin_method.py` from the repository root with Python 3.10+. Ten offline checks test rules and fixtures. See the [live protocol](../tests/butorin_method/protocol.md) for separate agent tests.

© 2026 Oleg Butorin. Released under the [MIT License](../LICENSE), including v0.7.4. [Inspiration and attribution](sources.md) · [Changes](../CHANGELOG.md) · [Contributing](../CONTRIBUTING.md)
