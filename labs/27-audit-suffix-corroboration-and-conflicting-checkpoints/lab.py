"""Toy audit review: consistency and independent observation are separate."""
from hashlib import sha256
import json

def extend(anchor, events):
    digest = anchor
    for event in events:
        body = json.dumps(event,sort_keys=True,separators=(",",":")).encode()
        digest = sha256(digest.encode()+b"|"+body).hexdigest()
    return digest

def review(anchor, events, claimed, observations):
    if not events:
        return "EMPTY_SUFFIX"
    if extend(anchor, events) != claimed:
        return "DIGEST_MISMATCH"
    by_origin = {}
    for origin, digest in observations:
        by_origin.setdefault(origin,set()).add(digest)
    if any(len(values)>1 for values in by_origin.values()):
        return "ORIGIN_CONFLICT"
    reported = {next(iter(values)) for values in by_origin.values()}
    if reported and reported != {claimed}:
        return "CHECKPOINT_CONFLICT"
    if len(by_origin)<2:
        return "CONSISTENT_BUT_UNCORROBORATED"
    return "CORROBORATED_CANDIDATE"

def main():
    anchor = sha256(b"fictional checkpoint").hexdigest()
    events = [{"seq":3,"kind":"READ"},{"seq":4,"kind":"DENY"}]
    good = extend(anchor,events)
    other = extend(anchor,[{"seq":3,"kind":"OTHER"}])
    cases = [
        (events,good,[],"CONSISTENT_BUT_UNCORROBORATED"),
        (events,good,[("a",good)],"CONSISTENT_BUT_UNCORROBORATED"),
        (events,good,[("a",good),("a",good)],"CONSISTENT_BUT_UNCORROBORATED"),
        (events,good,[("a",good),("b",good)],"CORROBORATED_CANDIDATE"),
        (events,good,[("a",good),("b",other)],"CHECKPOINT_CONFLICT"),
        (events,good,[("a",good),("a",other)],"ORIGIN_CONFLICT"),
        (events,other,[],"DIGEST_MISMATCH"),
        ([],anchor,[],"EMPTY_SUFFIX"),
    ]
    for suffix,claimed,rows,expected in cases:
        actual = review(anchor,suffix,claimed,rows)
        assert actual == expected,(actual,expected)
        print(actual)
    print(f"{len(cases)}/{len(cases)} synthetic checkpoint checks passed")

if __name__ == "__main__":
    main()
