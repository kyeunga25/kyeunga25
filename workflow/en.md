# How I build products with AI agents

[繁體中文](README.md) · [简体中文](zh-Hans.md) · **English** · [Profile](../en.md) · [Project archive](https://k-y.cc/archive-en.html)

In [AisleStage](https://k-y.cc/archive-en.html#aislestage), changing one price affects three images and an approval. A change that crosses several screens is a useful example of how I divide the work and decide whether an AI suggestion covers the whole problem.

## 01　Write the acceptance criteria first

I walk through the current flow, check versions, code and tests, then name the person and the outcome in one sentence. An operator should approve a single product brief before exporting three layouts. I write down failures alongside the successful path.

| Input or action | Expected outcome | Where to check |
| --- | --- | --- |
| Missing product photo | Flag the gap and block approval | Form and plan validation |
| Change the price after approving revision 1 | Invalidate approval for all three assets | Workspace and revision rules |
| An older tab submits revision 1 | Reject the stale version and keep the new data | Original service tests |
| Approve revision 2 | Show the same new price in all formats | Preview each layout |

This is an example test plan. The demo covers a price change and fresh approval. Cross-tab server checks require the original service.

## 02　Give each agent a clear scope

I inspect the working tree and outstanding edits first. For parallel work, one agent can handle prompts and button states, another can check revision rules, and a reviewer can challenge both with stale tabs, retries and missing inputs. I agree on the shared data format up front and integrate the changes myself.

I match the tool to the task. I compare approaches during exploration, share the minimum relevant files for implementation and give reviewers a focused diff, synthetic fixtures and expected results. Account data, credentials and private records stay in a controlled environment. My [example Codex instructions](../codex/AGENTS.example.md) show one way to specify those boundaries.

## 03　Check the output against the product

- For [Anisonary](https://github.com/kyeunga25/anisonary), song titles and credits need sources. AI can organise candidates. I verify official records and leave gaps when the evidence is missing.
- [RigStage](https://k-y.cc/archive-en.html#rigstage) separates compatibility rules, model jobs and human review. After retrying a simulated failure, I look for duplicate results.
- [StudyMix AI](https://k-y.cc/archive-en.html#studymix) taught me to distinguish playback from musical evaluation. Even a clean loop needs separate comparisons of pitch, rhythm and blind recognition against a known melody.
- [Personal Space](https://k-y.cc/archive-en.html#personal-space) gives readers and editors different permissions. When checking unpublishing, I also check direct image links and curated editions.

## 04　Integrate, test and deliver

I review the full diff for unintended edits, sensitive material and licensing, then run the relevant type checks, unit tests and builds. I walk through desktop and phone layouts with attention to keyboard controls, long labels, language changes and error recovery.

I record local checks, PR and CI results and production observations separately. After release approval, I verify the public address, version and visible behaviour. When development stops, I keep the source revision, public screens and open questions separate.

## Example handoff

> **Goal**　Require fresh approval after a price change.
>
> **Scope**　Workspace revision state and its tests.
>
> **Reproduction**　Approve → edit price → try old revision → approve again.
>
> **Acceptance**　All three previews update and the old approval expires.
>
> **Limit**　A local fixture cannot verify a remote queue.
