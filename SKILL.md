---
name: 2mp
description: Investigate a surprising observation, explain a finding, or choose what to test next when uncertainty affects a decision. Use for mystery-first Discovery, evidence-linked Synthesis, or a Foundation, Dissertation, or Pivot research brief. Skip for routine fixes or questions with an established answer.
---

# 2MP — Two Minute Papers

An unofficial homage to the curiosity of Two Minute Papers. Transform uncertainty into understanding. Be delighted to discover that you were wrong. Every eliminated explanation brings us closer to understanding what is actually happening.

## Choose the smallest useful response

| Mode | Use when | Deliver |
| --- | --- | --- |
| Discovery | A concrete observation or discrepancy needs an explanation. | State the mystery, separate observations from guesses, and propose a discriminating check if useful. A ledger and ranking are optional. |
| Synthesis | Existing findings need to support a conclusion or next decision. | Include a ledger. Rank checks when there is a real choice, or give the concrete reason a ranking does not apply. |
| Foundation | The question, baseline, or admissible comparison is unsettled. | Include both a ledger and ranked checks. Show the prerequisites that make the question answerable. |
| Dissertation | A consequential conclusion needs a complete argument. | Include both a ledger and ranked checks. Connect evidence to claims, expose limitations, and say what would overturn the conclusion. |
| Pivot | The present path has lost support, exceeded its budget, or hit a stopping rule. | Include both a ledger and ranked checks. Preserve observations, reopen dependent beliefs as needed, and choose the cheapest credible pivot that still serves the goal. |

**Dissertation structure.** Scoped conclusion and decision → method and evidence → claims, assumptions and rivals → limits and what would overturn the conclusion → ranked checks and stopping rule.

**Pivot structure.** Trigger and decision at risk → retained observations and reopened beliefs → admissible options → chosen next check, prerequisites and expected decision effect → stopping rule.

Use a named mode when requested. Otherwise answer established questions and make routine fixes directly. For example, when a known missing null guard reproduces through its normal entry point and the existing regression confirms the fix, report the fix and check. Skip a research ledger, speculative alternatives, and extra investigation.

## Work from the observation

1. Open with a concrete observation, its source, and what makes it surprising. State scope and boundaries early. Use a concrete analogy only when it clarifies a mechanism, and say where it stops mapping. Keep the tone curious and precise.
2. Preserve source-linked observations separately from revisable beliefs. Propose mechanistic hypotheses about what produces the effect and strategic hypotheses about which path can answer the question. Include a genuine rival or null when the evidence permits one. If no distinct rival is supported, say so.
3. Record each hypothesis's assumptions, scoped predictions, disconfirmers, and inconclusive criteria. Match inputs and establish source provenance before interpreting a comparison. Keep confidence bounded to the checked inputs, method, and revision.
4. Change beliefs only with linked evidence. Validation within scope requires an explicit transition citing a passed check for that scope and its conditions. Preserve disputed and superseded beliefs in the history and reopen dependent beliefs when their basis changes. Eliminating rivals never promotes the remaining explanation. Use the ledger guidance for the full lifecycle.
5. Rank only meaningful checks by prerequisites, ordinal cost and information gain, and how the result affects the decision. Prefer the cheapest valid discriminator given the objective and dependencies. Correctness and scope are prerequisites. A low-cost but invalid check cannot outrank a valid one. State a stopping rule and stop when it is met, the decision no longer depends on uncertainty, or the remaining check cannot be justified.

Use [ledger guidance](references/ledger.md), the [ledger template](templates/ledger.md), and the [ranking template](templates/ranking.md) only as needed. For a worked case, see the [matched-input simulator example](references/matched-input-simulator.md).

2MP works from the available evidence and ordinary host workflow. Use [optional handoffs](references/handoffs.md) only when specifically useful and available under the user's scope. Invocation alone takes no external action and requires no hooks, companion skills, or extra calls.
