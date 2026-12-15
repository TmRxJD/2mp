# Research ledger

Keep facts as scoped observations with stable evidence IDs and source anchors. A source can be an artifact and line, revision and command output, or experiment and run identifier. Record failed, missing and inconclusive observations with their actual limits. Keep each hypothesis's claim, assumptions, predictions, disconfirmers, inconclusive criteria and confidence separate from observations. Record an empty assumption list when there are no material assumptions to carry forward.

| Transition | When to record it |
| --- | --- |
| Newly discovered | A new explanation is suggested. Identify the observation that prompted it and what remains to be established. |
| Supported | Positive evidence matches a prediction and discriminates where the claim needs it. State the remaining boundary. |
| Validated within scope | An identified check passed under recorded conditions and directly tests the claim within the stated scope. Link the check as evidence and preserve the conditions under which the result holds. |
| Disputed | Admissible evidence materially conflicts. Cite the competing observations and name what would resolve the conflict. |
| Weakened | Evidence conflicts with a prediction without ruling the claim out in its full scope. |
| Eliminated | An admissible result meets a disconfirming condition within the stated scope. Narrow the scope first if the result covers only a subset. |
| Unresolved | The evidence is missing, inconclusive, superseded or insufficiently discriminating. |
| Outside scope | The explanation is outside the question or valid comparison. Record the scope basis. |
| Invalidated | A dependency or version, implementation, assumption, contradiction, or change of scope undercuts a prior belief. Append the evidence and category, then reopen dependent conclusions. |
| Superseded | A different recorded hypothesis replaces this formulation. Link the replacement and the evidence that justifies the change. The new hypothesis needs its own grounds. |

Keep observations and transitions in chronological order. If present, `supersedes` links a correcting observation to an earlier evidence ID. Use a separate hypothesis ID for each claim or scope tracked independently. Each transition links to evidence, including inconclusive checks, scope boundaries and failed prerequisites. The latest transition gives the current state, scope and confidence. An invalidated belief is open again. Fresh evidence is needed to restore support and a fresh passing check is needed to validate again. There is no automatic promotion from eliminating rivals, adding observations, narrowing scope, superseding a claim or removing a dispute.

In Discovery, a few sentences are often enough. Use the [Markdown template](../templates/ledger.md) for a durable ledger or the optional [JSON schema](../schemas/ledger.schema.json). For validation, `check_evidence` identifies an observation in the transition's `evidence` list. That observation records a `passed` check with its conditions and uses the same scope as the validation. The recorded scope must fit the claim and the research question. The deterministic fixture checker verifies the links and matching scope labels. Assess substantive coverage and validity from the evidence.

To persist a ledger, write to a user-authorized project artifact with a question, scope, evidence IDs, and last confirmed revision or date. Link any handoff to the artifact, exact section or record IDs, outstanding question, and stopping rule. When reopening, verify the authority and revision of the relevant evidence. Add a new observation for a changed source and append the resulting belief transition. Old evidence and transitions remain readable. If persistence is unavailable, return the ledger inline with its references.
