# 2MP — Two Minute Papers

2MP is a portable agent skill for explaining surprising observations and deciding what would resolve real uncertainty. It is an unofficial homage to Two Minute Papers and has no affiliation with the channel.

Add this repository's root as the `2mp` skill directory in an Agent Skills-compatible host. Use the host's skill invocation, for example:

> Use $2mp to explain why these two matched simulator runs first diverge, and propose the cheapest check that could discriminate between the remaining explanations.

Use Discovery for an open mystery and Synthesis to make sense of existing findings. Request Foundation, Dissertation, or Pivot explicitly when you need a baseline, a fully supported argument, or a change of direction respectively. Routine fixes can proceed directly.

[Skill instructions](SKILL.md) · [Worked example](references/matched-input-simulator.md) · [Ledger schema](schemas/ledger.schema.json)

The skill itself has no runtime dependencies. To check the examples, use Python 3.10+ with `jsonschema` 4.x installed and run `python evals/check.py`. The fixtures check format and evidence bookkeeping. Assess the quality of explanations, evidence and rankings in actual use.
