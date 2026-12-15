"""Run deterministic structural and evidence-link checks for the ledger fixtures."""

from copy import deepcopy
import json
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "evals" / "fixtures"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def validate(record, validator):
    validator.validate(record)
    if "ledger" not in record:
        return

    ledger = record["ledger"]
    observations = {}
    corrections = {}
    for position, observation in enumerate(ledger["observations"]):
        evidence_id = observation["id"]
        if evidence_id in observations:
            raise ValueError(f"Duplicate evidence ID {evidence_id}")
        previous = observation.get("supersedes")
        if previous is not None:
            if previous not in observations:
                raise ValueError(f"{evidence_id} supersedes evidence that has yet to be recorded")
            corrections.setdefault(previous, position)
        observations[evidence_id] = (position, observation)

    hypothesis_ids = {item["id"] for item in ledger["hypotheses"]}
    if len(hypothesis_ids) != len(ledger["hypotheses"]):
        raise ValueError("Duplicate hypothesis IDs")

    latest = {}
    reopened_at = {}
    for transition in ledger["transitions"]:
        hypothesis_id = transition["hypothesis"]
        if hypothesis_id not in hypothesis_ids:
            raise ValueError(f"Unknown hypothesis {hypothesis_id}")
        unknown = sorted(set(transition["evidence"]) - observations.keys())
        if unknown:
            raise ValueError(f"Unknown evidence {', '.join(unknown)}")
        prior = latest.get(hypothesis_id)
        if prior and prior["state"] == "superseded":
            raise ValueError(f"{hypothesis_id} was already superseded")

        state = transition["state"]
        position = max(observations[evidence_id][0] for evidence_id in transition["evidence"])
        if state == "invalidated":
            if not prior:
                raise ValueError(f"{hypothesis_id} has no prior belief to invalidate")
            reopened_at[hypothesis_id] = max(reopened_at.get(hypothesis_id, -1), position)
        if state == "superseded":
            replacement = transition["superseded_by"]
            if replacement == hypothesis_id or replacement not in hypothesis_ids:
                raise ValueError(f"{hypothesis_id} needs a different recorded replacement hypothesis")
            if latest.get(replacement, {}).get("state") == "superseded":
                raise ValueError(f"Replacement hypothesis {replacement} was already superseded")
        if state == "supported" and position <= reopened_at.get(hypothesis_id, -1):
            raise ValueError(f"{hypothesis_id} needs fresh evidence after invalidation")
        if state == "validated_within_scope":
            check_id = transition["check_evidence"]
            if check_id not in transition["evidence"]:
                raise ValueError(f"Validation check {check_id} must be linked as evidence")
            check_position, observation = observations[check_id]
            if observation.get("check", {}).get("outcome") != "passed":
                raise ValueError(f"Validation check {check_id} must have passed")
            if observation["scope"] != transition["scope"]:
                raise ValueError(f"Validation check {check_id} must match the transition scope")
            if check_position <= reopened_at.get(hypothesis_id, -1):
                raise ValueError(f"{hypothesis_id} needs a fresh check after invalidation")
            if check_id in corrections and corrections[check_id] <= position:
                raise ValueError(f"Validation check {check_id} was superseded")
        latest[hypothesis_id] = transition

    if latest.keys() != hypothesis_ids:
        raise ValueError("Each hypothesis requires an evidence-linked transition")
    for hypothesis_id, transition in latest.items():
        if transition.get("check_evidence") in corrections:
            raise ValueError(f"{hypothesis_id} must reopen a validation with a superseded check")


def expect_rejection(label, record, validator, exception, substring):
    try:
        validate(record, validator)
    except exception as error:
        if substring not in str(error):
            raise AssertionError(f"{label} failed for an unexpected reason: {error}") from error
        print(f"PASS rejects {label}")
    else:
        raise AssertionError(f"{label} was accepted")


def check_lifecycle(foundation, validator):
    def change_validation(**changes):
        record = deepcopy(foundation)
        record["ledger"]["transitions"][-1].update(changes)
        return record

    cases = (
        ("unlinked check", change_validation(evidence=["E1"]), ValueError, "must be linked"),
        ("widened validation", change_validation(scope="All waves"), ValueError, "must match"),
        ("validation fields on support", change_validation(state="supported"), ValidationError, "not be valid"),
    )
    for label, record, exception, message in cases:
        expect_rejection(label, record, validator, exception, message)

    for field, section in (
        ("assumptions", "hypotheses"),
        ("check_evidence", "transitions"),
    ):
        record = deepcopy(foundation)
        del record["ledger"][section][-1][field]
        expect_rejection(f"missing {field}", record, validator, ValidationError, field)

    for outcome in ("failed", "inconclusive"):
        record = deepcopy(foundation)
        record["ledger"]["observations"][-1]["check"]["outcome"] = outcome
        expect_rejection(f"{outcome} check", record, validator, ValueError, "must have passed")

    record = deepcopy(foundation)
    record["ledger"]["observations"][-1]["check"]["conditions"] = []
    expect_rejection("validation without conditions", record, validator, ValidationError, "non-empty")

    pivot = read_json(FIXTURES / "pivot.json")
    invalidated = pivot["ledger"]["transitions"][-1]
    record = deepcopy(pivot)
    del record["ledger"]["transitions"][-1]["invalidator"]
    expect_rejection("missing invalidator", record, validator, ValidationError, "invalidator")

    record = deepcopy(pivot)
    record["ledger"]["transitions"].pop()
    expect_rejection("unresolved supersession of a check", record, validator, ValueError, "must reopen")

    validation = foundation["ledger"]["transitions"][-1]
    record = deepcopy(pivot)
    record["ledger"]["transitions"].append(deepcopy(validation))
    expect_rejection("revalidating with a stale check", record, validator, ValueError, "needs a fresh check")

    record = deepcopy(pivot)
    fresh = deepcopy(foundation["ledger"]["observations"][-1])
    fresh.update(id="E4", source="Synthetic recapture, verified live-event mode")
    record["ledger"]["observations"].append(fresh)
    validate(record, validator)
    print("PASS accepts fresh evidence with the belief still open")

    record["ledger"]["transitions"].append({**validation, "evidence": ["E1", "E4"], "check_evidence": "E4"})
    validate(record, validator)
    print("PASS accepts explicit revalidation with a fresh check")

    record = deepcopy(pivot)
    history = record["ledger"]["transitions"]
    disputed = {key: value for key, value in invalidated.items() if key != "invalidator"}
    disputed.update(state="disputed", evidence=["E2", "E3"], reason="The two sources conflict on capture mode.")
    history.insert(-1, disputed)
    validate(record, validator)
    print("PASS accepts a disputed belief in the history")

    record = deepcopy(foundation)
    ledger = record["ledger"]
    revised = deepcopy(ledger["hypotheses"][0])
    revised.update(id="H3", claim="Changing this seed changes the sequence in the bounded rerun.")
    ledger["hypotheses"].append(revised)
    superseded = {
        **disputed,
        "state": "superseded",
        "evidence": ["E2"],
        "reason": "The rerun supports the narrower seed claim.",
        "superseded_by": "H3",
    }
    ledger["transitions"] += [superseded, {**validation, "hypothesis": "H3"}]
    validate(record, validator)
    print("PASS accepts scoped replacement with its own transition")
    superseded["superseded_by"] = "H99"
    expect_rejection("unknown replacement", record, validator, ValueError, "recorded replacement")


def main():
    schema = read_json(ROOT / "schemas" / "ledger.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)

    for name in ("discovery", "foundation", "synthesis", "pivot"):
        validate(read_json(FIXTURES / f"{name}.json"), validator)
        print(f"PASS accepts {name}")

    foundation = read_json(FIXTURES / "foundation.json")
    dissertation = deepcopy(foundation)
    dissertation["mode"] = "dissertation"
    validate(dissertation, validator)
    print("PASS accepts dissertation")

    rejected = read_json(FIXTURES / "rejected-dangling-evidence.json")
    expect_rejection("dangling evidence", rejected, validator, ValueError, "Unknown evidence E99")

    for name in ("foundation", "synthesis", "pivot"):
        record = read_json(FIXTURES / f"{name}.json")
        del record["ledger"]
        expect_rejection(f"{name} without ledger", record, validator, ValidationError, "'ledger'")

    for name, complete in (
        ("foundation", foundation),
        ("dissertation", dissertation),
        ("pivot", read_json(FIXTURES / "pivot.json")),
    ):
        record = deepcopy(complete)
        del record["ranking"]
        expect_rejection(f"{name} without ranking", record, validator, ValidationError, "'ranking'")

    synthesis = read_json(FIXTURES / "synthesis.json")
    del synthesis["ranking_omitted"]
    expect_rejection(
        "synthesis without a ranking or rationale", synthesis, validator, ValidationError, "any of"
    )
    synthesis["ranking"] = foundation["ranking"]
    validate(synthesis, validator)
    print("PASS accepts synthesis with ranking")

    unsupported = deepcopy(foundation)
    unsupported["ledger"]["transitions"][-1]["evidence"] = []
    expect_rejection(
        "unsupported transition", unsupported, validator, ValidationError, "non-empty"
    )

    invalidated = read_json(FIXTURES / "pivot.json")
    invalidated["ledger"]["observations"][-1]["supersedes"] = "E99"
    expect_rejection(
        "invalid supersession", invalidated, validator, ValueError, "yet to be recorded"
    )

    invented = deepcopy(foundation)
    invented["ledger"]["transitions"][0]["hypothesis"] = "H99"
    expect_rejection("unknown hypothesis", invented, validator, ValueError, "Unknown hypothesis H99")

    check_lifecycle(foundation, validator)


if __name__ == "__main__":
    main()
