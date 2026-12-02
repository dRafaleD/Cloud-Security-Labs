def effective(allow, deny):
    """Exact-match toy permissions: (principal, environment, resource, action)."""
    def validate(entries):
        result = set()
        for entry in entries:
            if not isinstance(entry, tuple) or len(entry) != 4:
                raise ValueError("four-part permission required")
            if any(not isinstance(x, str) or not x or "*" in x for x in entry):
                raise ValueError("nonempty exact-match fields required")
            result.add(entry)
        return result
    return validate(allow) - validate(deny)

def review(old_allow, old_deny, new_allow, new_deny, approved_grants):
    old = effective(old_allow, old_deny)
    new = effective(new_allow, new_deny)
    approved = effective(approved_grants, [])
    grants = new - old
    return {"granted": grants, "revoked": old - new,
            "unapproved": grants - approved, "accepted": not bool(grants - approved)}
