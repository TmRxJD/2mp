# Worked example · matched simulator inputs

This synthetic case illustrates a method. Two simulator runs have the same visible settings and differ first at wave 241. The discrepancy appears on a ranged-enemy spawn. Why would identical settings yield different enemies?

- **E1, observation.** Both reports display the same loadout, mode and tier. The reports omit the effective spawn seed.
- **E2, observation.** A resolved-input comparison verifies the revision, pre-window state and effective settings match except for the spawn seed. Run A used seed 31 and run B used seed 38.
- **E3, observation.** A bounded repeat changes only run B's spawn seed to 31. The emitted enemy type and order then match through wave 241. Later waves and resource totals were outside the window.

**H1 · Mechanistic.** A seed mismatch changes the spawn sequence. This assumes the captures reflect the actual emitted events. It predicts that equalizing the effective seeds, with other effective inputs held fixed, removes the observed difference. A persistent divergence under that control would disconfirm the explanation as sufficient. E2 makes it newly discovered. E3 validates it for the emitted sequence through wave 241 under the matched revision, pre-window state, seed and other effective settings.

**H2 · Mechanistic rival.** A spawn rule diverges on the same encounter because the runners dispatch events in a different order. It predicts that the difference survives matched effective inputs and appears in the dispatch trace. E3 eliminates a dispatch difference *as the cause of this emitted sequence* in this window. Different ordering that has no effect on this sequence, later differences, and aggregate side effects remain unresolved.

**H3 · Strategic.** Comparing visible settings first is enough to decide whether to inspect the engine. It predicts that both reports expose all inputs relevant to this discrepancy. E2 eliminates that claim and changes the strategy to comparing resolved inputs first.

| Order | Check | Prerequisites | Cost | Gain | Decision |
| --- | --- | --- | --- | --- | --- |
| 1 | Compare resolved input dumps | Identifiable inputs for both runs | Low | High | A mismatch blocks parity interpretation. |
| 2 | Compare a matched wave window | Matched seed, state, revision, settings and capture contract | Medium | High | A remaining divergence warrants tracing the first differing event. |
| Deferred | Replay the full run | Matched effective inputs and a question the window cannot answer | High | Low for this question | Consider it for a decision about later waves or aggregate results. |

**Stopping rule.** Stop this investigation when the bounded, matched window resolves the first reported difference or a prerequisite prevents a valid comparison. In this case, E3 satisfies the rule. No conclusion about subsequent waves, real-run scoring or total earnings follows from it.

For a routine no-op, suppose a known null guard was deleted and the existing test fails on that exact code path. Restore the guard and rerun the targeted regression. A 2MP brief would add overhead to an established explanation and existing check.
