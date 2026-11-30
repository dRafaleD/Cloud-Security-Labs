def decision(rules, scope):
    effects={effect for effect,*parts in rules if tuple(parts)==scope}
    return "allow" if effects=={"allow"} else "deny"

def review(before, after, matrix):
    result=[]
    for scope, expected in matrix:
        if expected not in {"allow","deny"}:
            raise ValueError("invalid requirement")
        old,new=decision(before,scope),decision(after,scope)
        if new!=expected:
            result.append((scope,"regression" if old==expected else "existing_violation",
                           "excess_access" if new=="allow" else "missing_access"))
    return result

if __name__ == "__main__":
    scope=("read","bucket","dev")
    assert review([("allow",*scope)],[],[(scope,"allow")])==[(scope,"regression","missing_access")]
    assert review([],[],[(scope,"deny")])==[]
    print("policy matrix smoke checks passed")
