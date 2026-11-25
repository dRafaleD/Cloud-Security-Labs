"""Provider-neutral fictional IAM policy matrix; no cloud API."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Rule:
    effect: str
    role: str
    action: str
    resource: str

RULES=[
    Rule("allow","reader","read","report"),
    Rule("allow","operator","read","report"),
    Rule("allow","operator","write","report"),
    Rule("allow","auditor","read","audit"),
    Rule("deny","operator","write","audit"),
    Rule("allow","operator","write","audit"), # Demonstrate explicit deny precedence.
]
TENANTS={"alice":"alpha","bob":"alpha","carol":"beta","dave":"alpha"}
ROLES={"alice":"reader","bob":"operator","carol":"reader","dave":"auditor"}

def evaluate(actor, action, resource, tenant, active=True):
    if actor not in TENANTS or active is not True:
        return "DENY_IDENTITY"
    if TENANTS[actor]!=tenant:
        return "DENY_TENANT"
    matches=[r.effect for r in RULES if (r.role,r.action,r.resource)==
             (ROLES[actor],action,resource)]
    if "deny" in matches:
        return "EXPLICIT_DENY"
    if "allow" in matches:
        return "ALLOW"
    return "DEFAULT_DENY"

def main():
    cases=[
        ("alice","read","report","alpha",True,"ALLOW"),
        ("alice","write","report","alpha",True,"DEFAULT_DENY"),
        ("alice","read","audit","alpha",True,"DEFAULT_DENY"),
        ("bob","read","report","alpha",True,"ALLOW"),
        ("bob","write","report","alpha",True,"ALLOW"),
        ("bob","write","audit","alpha",True,"EXPLICIT_DENY"),
        ("bob","read","audit","alpha",True,"DEFAULT_DENY"),
        ("bob","delete","report","alpha",True,"DEFAULT_DENY"),
        ("carol","read","report","beta",True,"ALLOW"),
        ("carol","read","report","alpha",True,"DENY_TENANT"),
        ("dave","read","audit","alpha",True,"ALLOW"),
        ("dave","write","audit","alpha",True,"DEFAULT_DENY"),
        ("dave","read","report","alpha",True,"DEFAULT_DENY"),
        ("alice","read","report","alpha",False,"DENY_IDENTITY"),
        ("unknown","read","report","alpha",True,"DENY_IDENTITY"),
        ("alice","read","unknown","alpha",True,"DEFAULT_DENY"),
    ]
    for *args, expected in cases:
        result=evaluate(*args)
        assert result==expected,(args,result)
        print(f"{args[0]:8} {args[1]:7} {args[2]:8} {result}")
    assert sum(expected=="ALLOW" for *_,expected in cases)==5
    print("16 policy cases + 1 aggregate check passed")

if __name__=="__main__":
    main()
