"""Review fictional effective grants against an exact resource inventory."""
REQUIRED={("reader","read","alpha/report")}
APPROVED=REQUIRED|{("auditor","read","alpha/audit")}
INVENTORY={"alpha/report","alpha/audit","beta/report"}

def review(grants):
    if any(resource not in INVENTORY for _,_,resource in grants):
        return "UNKNOWN_SCOPE"
    if grants-APPROVED:
        return "EXCESS_SCOPE"
    if REQUIRED-grants:
        return "MISSING_REQUIRED"
    return "CANDIDATE"

def main():
    cases=[
        (REQUIRED,"CANDIDATE"),
        (APPROVED,"CANDIDATE"),
        (REQUIRED|{("reader","read","beta/report")},"EXCESS_SCOPE"),
        (REQUIRED|{("reader","write","alpha/report")},"EXCESS_SCOPE"),
        (REQUIRED|{("reader","read","alpha/*")},"UNKNOWN_SCOPE"),
        (REQUIRED|{("reader","read","missing")},"UNKNOWN_SCOPE"),
        (set(),"MISSING_REQUIRED"),
        ({("auditor","read","alpha/audit")},"MISSING_REQUIRED"),
    ]
    for grants,want in cases:
        got=review(grants)
        assert got==want,(got,want)
        print(got)
    print("8/8 resource scope cases passed")

if __name__=="__main__":
    main()
