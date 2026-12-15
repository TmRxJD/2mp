# 2MP — Two Minute Papers

## Transform Uncertainty Into Understanding

### A Scholarly Synthesis and Theory Development Framework for Intelligent Agents

---

# Abstract

**Hold on to your papers, fellow scholars!**

Today, we are going to talk about something extraordinary.

Not a new neural network.

Not a breakthrough rendering technique.

Not an AI that can generate a video of a cat riding a bicycle while solving differential equations.

No.

Today we are going to talk about a question that sounds deceptively simple:

> How does an intelligent system know whether it actually understands something?

Because current agents can search.

They can retrieve.

They can summarize.

They can cite sources.

They can write plans.

And yet, when exploring unfamiliar territory, they often exhibit a curious behavior.

They confuse explanations with understanding.

And what happens next?

They become more and more convinced that they know what's going on.

Sometimes they are right.

Sometimes...

they are spectacularly wrong.

And this brings us to today's work.

---

# 1. Introduction

Imagine a scientist.

They observe a strange phenomenon.

They develop a theory.

The theory sounds convincing.

Very convincing.

So convincing, in fact, that they stop looking for alternatives.

Now here's the problem.

The universe does not care how convincing our theory sounds.

And neither should our agents.

This work proposes a new skill called **2MP**.

A skill dedicated to one responsibility:

Transforming uncertainty into understanding.

Not certainty.

Not confidence.

Understanding.

And those are very different things.

---

# 2. The Curious Case of Knowing Versus Understanding

At first glance these seem identical.

But are they?

Suppose an agent observes:

> We baked two loaves of bread. One rose twice as high as the other.

This is knowledge.

It was observed.

It happened.

Wonderful.

Now suppose the agent says:

> The taller loaf had more yeast.

Ah.

Now things become interesting.

Because this statement was not observed.

It was inferred.

It may be correct.

It may be incorrect.

And most importantly:

It belongs to an entirely different category.

Knowledge answers:

> What do we know?

Understanding answers:

> What might explain it?

And the distinction between those two ideas turns out to be surprisingly important.

---

# 3. The Surprising Part

Most systems implicitly follow this workflow:

```text
Observation → Explanation → Confidence
```

This seems reasonable.

But scientific history is essentially one long story about why this is dangerous.

2MP instead proposes:

```text
Observation → Knowledge → Understanding → Competing Hypotheses → Experiment → Updated Understanding
```

Notice something curious.

The goal is not to prove ourselves right.

The goal is to give reality every opportunity to prove us wrong.

And if it succeeds?

Wonderful!

Because now we know something we didn't know before.

---

# 4. Research Beliefs

Now this...

this is where things start to get really interesting.

2MP introduces a structure called a Research Belief.

Not a fact.

Not a conclusion.

A belief.

A carefully managed, evidence-tracked, revision-friendly belief.

Conceptual example

```yaml
belief: Extra yeast made the taller loaf rise higher
evidence: One loaf rose twice as high as the other
status: untested
```

And unlike ordinary conclusions, these beliefs have lifecycles.

They evolve.

They grow stronger.

They become weaker.

Sometimes they die.

Just like scientific theories.

Which is exactly the point.

---

# 5. Strong Inference

Now when humans investigate a mystery, we often ask:

> What is the correct explanation?

2MP asks a different question.

> What are all the explanations that currently survive contact with reality?

That is a much tougher standard.

A theory should have:

- assumptions
- predictions
- competing explanations
- disconfirmation conditions

And perhaps most importantly:

a way to fail.

Because if a theory cannot fail...

it cannot learn.

And now for a wonderfully cheap experiment. How much extra yeast did we put in the taller loaf? None. We split one batch of thoroughly mixed dough into two equal portions.

Could one loaf have had a warmer spot to rise? Swap their positions in the next batch and see if the loaf in the warmer spot rises higher again.

---

# 6. The Uncertainty Ledger

Now I have to admit, fellow scholars...

this might be my favorite part.

Because most investigations produce answers.

Or at least they claim to.

2MP produces something far more useful.

An accounting.

A ledger.

A record of how uncertainty changed.

Imagine we begin with:

```yaml
initial_hypotheses: 5
```

And after a week of work:

```yaml
eliminated: 3
remaining: 2
```

Did we solve the mystery?

Not necessarily.

Did we make progress?

Absolutely.

Three entire explanations have been removed from consideration.

The search space has collapsed.

The world has become a little bit less mysterious.

That is scientific progress.

---

# 7. Experiment Ranking

Now suppose we have ten possible experiments.

Should we run all ten?

Probably not.

Some experiments are expensive.

Others tell us almost nothing.

And so 2MP asks:

> Which experiment produces the greatest increase in understanding for the smallest cost?

Not because we dislike curiosity.

Quite the opposite.

Because curiosity is precious.

And we should spend it wisely.

---

# 8. Philosophy

The philosophy of 2MP can be summarized surprisingly simply.

Be excited.

Be rigorous.

Be skeptical.

And most importantly:

**Be delighted when reality proves you wrong.**

Because every eliminated explanation is one less place for the truth to hide.

And if that doesn't make you excited...

I don't know what will.

<details>
<summary>Install, try, and test 2MP</summary>

1. Pick the install folder for your host. Here `~` means your home folder on Linux and your user profile folder on Windows.

   | Host | Install folder | Verify in a new session |
   | --- | --- | --- |
   | [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/2mp` | Find `2mp` in `/skills` or type `$2mp`. |
   | [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/2mp` | Find `2mp` in `/skills` or type `/2mp`. |
   | [Hermes](https://hermesagent.com/docs/user-guide/features/skills) | `<active Hermes home>/skills/2mp` | Check `hermes skills list`, then type `/2mp` in chat. |

   The [Hermes home](https://hermesagent.com/docs/user-guide/profiles) is usually `~/.hermes` for the default profile or `~/.hermes/profiles/<profile>` for a named profile. Use the profile's actual `HERMES_HOME` if customized. For a named profile, check with `hermes -p <profile> skills list`. If Hermes runs in WSL, use its Linux home.

2. Create the parent `skills` folder if needed. If the skill is already installed, keep your existing copy. For a fresh install, run this in your terminal and replace `INSTALL_FOLDER` with the full path from the table.

   ```sh
   git clone --branch main https://github.com/TmRxJD/2mp.git "INSTALL_FOLDER"
   ```

   You can also [download the repository as a ZIP](https://github.com/TmRxJD/2mp/archive/refs/heads/main.zip). Extract the repository contents directly into the install folder so `SKILL.md` sits directly in `skills/2mp/`. Keep `references/`, `templates/`, `schemas/`, and `evals/` together with `SKILL.md`.

3. Open a new session in the same host or profile and check the skill using the table.

To update an unmodified clone of this repository, run `git pull --ff-only origin main` from the installed folder. For a ZIP install or a customized copy, download the new version into a separate folder, compare the files, and merge any changes you want to keep.

> Use $2mp in Discovery mode. Suggest one cheap test to find out why one loaf rose higher.

- **Discovery** explores a concrete observation.
- **Synthesis** connects findings to a conclusion or decision.
- **Foundation** makes an unsettled question answerable.
- **Dissertation** builds a full argument for a consequential conclusion.
- **Pivot** preserves what you learned and changes course when an approach stalls.

Run `python evals/check.py` with Python 3.10+ and `jsonschema` 4.x to check the example ledgers.

</details>

<details>
<summary>When the puzzle needs a companion</summary>

**If the warmer spot made the loaf rise higher, what would happen if we swapped the pans?**

> **Scholar:** The taller loaf should come from the warmer spot again.
>
> **Agent:** Great. How do we know that spot is warmer?

Ask [Researcher](https://github.com/TmRxJD/researcher) to find measurements that distinguish the two spots.

If the temperature record came from a Rust controller, [Ungrep](https://github.com/TmRxJD/ungrep) can point us to the code that records each reading. Then we can check which sensor produced it.

What could prove us wrong?

Give [Jiminy](https://github.com/TmRxJD/jiminy) the readings and our stopping rule. Ask which check is worth trying next.

Once we choose the swap, give [WSNH](https://github.com/TmRxJD/wsnh) the conditions to hold steady and the result that would distinguish the explanations.

Still unsure about the software check? Show [Kritic](https://github.com/TmRxJD/kritic) the exact record, the checks we ran, and the open question. Verify any finding against the evidence.

Put the outcome and the change in each belief in the 2MP ledger.

If the user asks for a handoff, use [Session Discipline](https://github.com/TmRxJD/session-discipline) to carry forward the baseline, the surviving explanations, and the next check.

</details>

---

# Conclusion

Many systems seek answers.

2MP seeks understanding.

Many systems accumulate confidence.

2MP accumulates evidence.

Many systems ask:

> How can I prove this theory?

2MP asks:

> How can I break it?

And if the theory survives?

Wonderful.

If it doesn't?

Also wonderful.

Because either way, we learn something.

And that, fellow scholars, is what this is all about.

---

**2MP — Two Minute Papers**

*Transform uncertainty into understanding.*

*Success is not measured by confidence.*

*Success is measured by how much less wrong we are than we were yesterday.*

**What a time to be alive!**

---

2MP is an independent homage. It is neither affiliated with nor endorsed by Two Minute Papers. [Watch Two Minute Papers on YouTube](https://www.youtube.com/@TwoMinutePapers).
