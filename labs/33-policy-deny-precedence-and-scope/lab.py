def decision(rules, action, resource, environment):
    effects = {effect for effect, a, r, e in rules
               if (a, r, e) == (action, resource, environment)}
    return "allow" if effects == {"allow"} else "deny"

if __name__ == "__main__":
    rules = [("allow", "read", "bucket", "prod"),
             ("deny", "read", "bucket", "prod"),
             ("allow", "read", "bucket", "dev")]
    assert decision(rules, "read", "bucket", "prod") == "deny"
    assert decision(rules, "read", "bucket", "dev") == "allow"
    assert decision(rules, "write", "bucket", "dev") == "deny"
    assert decision(rules, "read", "other", "dev") == "deny"
    assert decision([], "read", "bucket", "dev") == "deny"
    print("5 cases passed")
