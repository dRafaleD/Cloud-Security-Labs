"""Synthetic audit hash-chain extension verification from an independently held anchor."""
from hashlib import sha256
import json

def step(previous: str, event: dict) -> str:
    blob = json.dumps(event, sort_keys=True, separators=(",", ":")).encode()
    return sha256(previous.encode() + b"|" + blob).hexdigest()

def chain(previous: str, events: list[dict]) -> str:
    for event in events:
        previous = step(previous, event)
    return previous

def new_state():
    original = [{"seq":1, "kind":"ISSUED"},{"seq":2, "kind":"ALLOWED"}]
    return {"height":2, "digest":chain("GENESIS", original), "witness_epoch":2}

def proposal(state, events):
    return {"from_height":state["height"], "from_digest":state["digest"],
            "events":events, "to_height":state["height"]+len(events),
            "to_digest":chain(state["digest"], events)}

def verify_extend(state, proof) -> str:
    if not isinstance(proof, dict) or set(proof) != {
        "from_height","from_digest","events","to_height","to_digest"
    }:
        return "MALFORMED"
    if (proof["from_height"],proof["from_digest"]) != (
            state["height"], state["digest"]):
        return "ANCHOR_MISMATCH"
    events = proof["events"]
    if not isinstance(events,list) or not events:
        return "EMPTY_EXTENSION"
    if len(events) > 10:
        return "EXCESS_EVENTS"
    for index, event in enumerate(events, state["height"]+1):
        if (not isinstance(event,dict) or set(event)!={"seq","kind"}
                or type(event["seq"]) is not int or event["seq"]!=index
                or not isinstance(event["kind"],str)):
            return "SEQUENCE_GAP"
    if proof["to_height"] != state["height"]+len(events):
        return "HEIGHT_MISMATCH"
    actual = chain(state["digest"],events)
    if proof["to_digest"] != actual:
        return "DIGEST_MISMATCH"
    state["height"] = proof["to_height"]
    state["digest"] = actual
    return "EXTENDED"

def main():
    state = new_state()
    items = [{"seq":3,"kind":"REVOKED"},{"seq":4,"kind":"DENIED"}]
    good = proposal(state, items)
    tests = [
        ("no extension", verify_extend(state,proposal(state,[])), "EMPTY_EXTENSION"),
        ("wrong anchor", verify_extend(state,{**good,"from_digest":"0"*64}), "ANCHOR_MISMATCH"),
        ("skipped sequence", verify_extend(state,proposal(state,[{"seq":3,"kind":"X"},{"seq":5,"kind":"Y"}])), "SEQUENCE_GAP"),
        ("wrong end height", verify_extend(state,{**good,"to_height":99}), "HEIGHT_MISMATCH"),
        ("wrong end digest", verify_extend(state,{**good,"to_digest":"0"*64}), "DIGEST_MISMATCH"),
        ("valid extension", verify_extend(state,good), "EXTENDED"),
        ("same proof replayed", verify_extend(state,good), "ANCHOR_MISMATCH"),
    ]
    later = proposal(state,[{"seq":5,"kind":"AUDITED"}])
    tests.append(("next extension",verify_extend(state,later),"EXTENDED"))
    for name,actual,expected in tests:
        assert actual==expected,(name,actual)
        print(f"{name:28} {actual}")
    assert state["height"] == 5 and state["witness_epoch"] == 2
    assert state["digest"] == later["to_digest"]
    print(f"{len(tests)+3}/{len(tests)+3} synthetic chain continuity checks passed")

if __name__ == "__main__":
    main()
