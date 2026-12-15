# 2MP

**Transform uncertainty into understanding.**

Can we make a discrepancy disappear by changing exactly one number?

Two simulator reports print the same loadout, mode, and tier. The runs agree until wave 241, when they disagree about a ranged-enemy spawn. The settings look identical. The enemies have apparently read a different script.

Before you look ahead, make a prediction. Would you open the spawn code first, or look for a number the reports forgot to print? And if you found such a number, what result would convince you it actually mattered?

## Abstract

2MP is a theory-building skill for AI agents. Start with something surprising, work out what could produce it, and design a check that would give different answers under different explanations. Here we put two hypotheses to that test on one synthetic simulator discrepancy.

## 1. The missing number

Start with the report itself. Call that observation **E1**. Both reports show the same loadout, mode, and tier. Neither prints the effective spawn seed. “The displayed settings match” fits on a line in the notebook. “The runs started with identical inputs” would need its own evidence.

The resolved input dumps give us **E2**. Revision, state before the window, and the other effective settings match. Run A uses spawn seed **31**. Run B uses **38**. There it is! Two runs can wear the same label and make different decisions.

A seed mismatch is now a strong mechanistic hypothesis, a claim about what produces the effect. We can make its prediction precise. Put 31 in B, hold the other effective inputs fixed, and the emitted enemy sequence should agree through wave 241. If the difference survives that control, the seed mismatch alone is insufficient. If we discover the captures are missing emitted events, the comparison is inconclusive.

There is a real rival. Perhaps the runners dispatch events in a different order and a spawn rule sees a different encounter. That explanation predicts a remaining difference even after the effective inputs match. A trace of the first differing event would tell us where to look next. This is strong inference. Commit the rivals to different predictions before you look at the result.

## 2. A small experiment with a satisfying result

Run B again with seed 31. Keep the revision, starting state, and other settings fixed. Compare the emitted types and their order in the same window.

**They match through wave 241.** That is **E3**, the passing check. Changing one input made the observed discrepancy disappear. We can validate the seed explanation for the emitted sequence in that window under the recorded conditions. Within that scope, the dispatch rival is eliminated as the cause of the difference we observed. The experiment has room for different internal ordering that leaves the sequence untouched.

Now look back at your first prediction. We had a strategic hypothesis too, a claim about which approach could answer the question. If the report exposed every input that mattered, comparing reports could tell us when to open the engine. E2 broke that rule. We have a better first move for the next mystery.

**Be delighted when reality proves you wrong.** You get to keep the evidence and spend less time on the next mystery.

## 3. The ledger remembers how we got here

The [worked example](references/matched-input-simulator.md) keeps E1–E3 as source-linked observations. The seed explanation enters the ledger as **newly discovered** on E2. On E3, append **validated within scope** and link the passing check and its conditions. The dispatch explanation's elimination is a separate entry. If we had only eliminated dispatch, we'd still owe the seed explanation its experiment.

What if tomorrow we learn the capture dropped an event? Append the new observation, invalidate the belief that depended on the capture, and reopen its dependent conclusions. The ledger lets us find the conclusions that need another look, even after we've forgotten the experiment.

<details>
<summary>What to write in the ledger</summary>

Give each observation a stable ID and a source anchor such as an artifact and line, a revision and command result, or a run identifier. Keep failures, missing data, and inconclusive results with their limits.

Give a belief its own ID. Write what it claims, what it assumes, what it predicts, what would disconfirm it, and what would leave it inconclusive. Record scope and confidence. Keep earlier transitions and their conditions readable. After invalidation, support needs fresh evidence and validation needs a fresh passing check.

The [ledger guide](references/ledger.md) covers disputed, weakened, superseded, and other states with the same evidence-linked history. Use the [Markdown template](templates/ledger.md) or the optional [JSON schema](schemas/ledger.schema.json) when you need a durable record.

</details>

## 4. How much should we spend on the next answer?

The input comparison was cheap and could tell us whether it was worth tracing the engine. The short controlled repeat cost more and could resolve the mystery. A full replay would cost more still and tell us little about this particular spawn that the short repeat couldn't.

<details>
<summary>See how the checks ranked</summary>

| Order | Check | Prerequisite | Cost | Information gain | What it changes |
| --- | --- | --- | --- | --- | --- |
| 1 | Compare resolved inputs | Both runs have identifiable input dumps | Low | High | A mismatch tells us to fix the comparison before interpreting parity. |
| 2 | Repeat the matched window | Matched seed, revision, starting state, settings, and capture conditions | Medium | High | A surviving difference warrants tracing the first differing event. |
| Deferred | Replay the whole run | Matched inputs and a decision the window cannot settle | High | Low for wave 241 | Consider it if the decision depends on later waves or totals. |

Low, medium, and high are ordinal judgments. Give their basis in the work required and the uncertainty the result could resolve. Prerequisites come first. Once a check is valid, pick the cheapest one that can distinguish the live explanations and affect the decision. If a check is blocked, name the missing prerequisite. A lone credible check earns a slot by explaining why it stands alone. The [ranking template](templates/ranking.md) leaves space for all of that.

</details>

Here we stop when the matched window resolves the first difference or a missing prerequisite prevents a valid comparison. We hit the first condition. Try one last prediction anyway. How much would these runs earn by the end? Wave 241 is quiet now, and we have exactly zero measurements of later earnings. That is a new question with a different stopping rule.

## 5. Five ways to use 2MP

<details>
<summary>Match a mode to your question</summary>

| Mode | Reach for it when | What to deliver |
| --- | --- | --- |
| **Discovery** | A concrete observation makes you ask why. | State the mystery, distinguish observations from beliefs, and suggest a check when it can help. A ledger and ranking are optional. |
| **Synthesis** | You have findings and need a conclusion or decision. | Include a ledger. Rank checks when there's a real choice, or explain why a ranking doesn't apply. |
| **Foundation** | The question, baseline, or comparison is unsettled. | Include a ledger, ranked checks, and the prerequisites for an answerable question. |
| **Dissertation** | A consequential conclusion needs a complete argument. | Include a ledger and ranked checks. Connect method and evidence to claims, assumptions, and rivals. Give the limits, what would overturn the conclusion, and when to stop. |
| **Pivot** | Your path lost support, spent its budget, or hit a stopping rule. | Include a ledger and ranked checks. Preserve observations, reopen affected beliefs, and pick the cheapest credible route toward the original decision. |

Use a named mode when requested. If a known missing null guard fails its existing regression, restore it and run the check. A good investigation can end before it begins.

</details>

## 6. Run your own episode

<details>
<summary>Install, invoke, and verify</summary>

Add this repository's root as the `2mp` skill directory in an Agent Skills-compatible host. Try this prompt using your host's skill invocation.

> Use $2mp in Discovery mode. Explain the first divergence in these two simulator runs. Show me one check that could distinguish the leading explanations.

The skill has no runtime dependencies. To verify the example ledgers, run `python evals/check.py` with Python 3.10+ and `jsonschema` 4.x. These checks cover format and evidence bookkeeping. Judge the quality of an explanation and the validity of its evidence in actual use.

[Skill instructions](SKILL.md) · [Worked example](references/matched-input-simulator.md) · [Optional handoffs](references/handoffs.md)

</details>

We changed one number in a simulator and found a bug in the way we ask questions. How many other experiments have a hidden seed?

And as always, thank you for watching.

---

2MP is an independent homage. It is neither affiliated with nor endorsed by Two Minute Papers. [Watch Two Minute Papers on YouTube](https://www.youtube.com/@TwoMinutePapers).
