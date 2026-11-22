"""Synthetic checkpoint bridge across witness membership epochs."""
from hashlib import sha256
import hmac
import json

KEYS = {"a": b"fictional-a", "b": b"fictional-b", "c": b"fictional-c"}
BASE = {"height": 4, "digest": "a" * 64}
HEAD = {"height": 5, "digest": "b" * 64,
        "previous_height": 4, "previous_digest": "a" * 64}

def new_state():
    return {"epoch": 1, "members": {"a", "b", "c"}, "anchor": dict(BASE)}

def proposal():
    return {"from_epoch": 1, "to_epoch": 2,
            "members": ["b", "c"], "base_height": 4, "base_digest": "a" * 64}

def canonical(proposed):
    return json.dumps(proposed, sort_keys=True, separators=(",", ":")).encode()

def vote(member, proposed):
    return member, hmac.new(KEYS[member], canonical(proposed), sha256).hexdigest()

def transition(state, proposed, votes, head) -> str:
    if (type(proposed["from_epoch"]) is not int
            or type(proposed["to_epoch"]) is not int
            or proposed["from_epoch"] != state["epoch"]
            or proposed["to_epoch"] != state["epoch"] + 1):
        return "INVALID_EPOCH"
    target = proposed["members"]
    if (not isinstance(target, list) or len(target) != len(set(target))
            or len(target) < 2 or not set(target) <= KEYS.keys()):
        return "INVALID_MEMBERS"
    if (proposed["base_height"], proposed["base_digest"]) != (
            state["anchor"]["height"], state["anchor"]["digest"]):
        return "ANCHOR_MISMATCH"
    authorized = set()
    for member, tag in votes:
        if member not in state["members"] or not isinstance(tag, str):
            continue
        expected = hmac.new(KEYS[member], canonical(proposed), sha256).hexdigest()
        if hmac.compare_digest(expected, tag):
            authorized.add(member)
    if len(authorized) < 2:
        return "INSUFFICIENT_VOTES"
    if (head["previous_height"], head["previous_digest"]) != (
            state["anchor"]["height"], state["anchor"]["digest"]):
        return "BROKEN_BRIDGE"
    if type(head["height"]) is not int or head["height"] <= state["anchor"]["height"]:
        return "BROKEN_BRIDGE"
    # Toy state change; not a durable or cryptographically verified log append.
    state["epoch"] += 1
    state["members"] = set(target)
    state["anchor"] = {"height": head["height"], "digest": head["digest"]}
    return "APPLIED"

def main():
    p = proposal()
    two = [vote("a", p), vote("b", p)]
    scenarios = [
        ("valid bridge", p, two, HEAD, "APPLIED"),
        ("one voter", p, [vote("a", p)], HEAD, "INSUFFICIENT_VOTES"),
        ("forwarded same vote", p, [vote("a", p)] * 2, HEAD, "INSUFFICIENT_VOTES"),
        ("forged vote", p, [vote("a", p), ("b", "0" * 64)], HEAD, "INSUFFICIENT_VOTES"),
        ("epoch jump", {**p, "to_epoch": 4}, [], HEAD, "INVALID_EPOCH"),
        ("old epoch", {**p, "to_epoch": 1}, [], HEAD, "INVALID_EPOCH"),
        ("anchor mismatch", {**p, "base_digest": "0" * 64}, [], HEAD, "ANCHOR_MISMATCH"),
        ("unregistered witness", {**p, "members": ["b", "unknown"]}, [], HEAD, "INVALID_MEMBERS"),
        ("wrong predecessor", p, two, {**HEAD, "previous_digest": "0"*64}, "BROKEN_BRIDGE"),
        ("no height advance", p, two, {**HEAD, "height": 4}, "BROKEN_BRIDGE"),
    ]
    for label, prop, votes, head, expected in scenarios:
        outcome = transition(new_state(), prop, votes, head)
        assert outcome == expected, (label, outcome)
        print(f"{label:26} {outcome}")
    state = new_state()
    assert transition(state, p, two, HEAD) == "APPLIED"
    assert transition(state, p, two, HEAD) == "INVALID_EPOCH"
    assert state["epoch"] == 2 and state["members"] == {"b", "c"}
    print(f"{len(scenarios)+3}/{len(scenarios)+3} toy epoch-bridge checks passed")

if __name__ == "__main__":
    main()
