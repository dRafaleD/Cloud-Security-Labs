def effective(allow, deny):
    return set(allow) - set(deny)

def review(old_allow, old_deny, new_allow, new_deny):
    old = effective(old_allow, old_deny)
    new = effective(new_allow, new_deny)
    return {"granted": new-old, "revoked": old-new, "retained": old & new}
