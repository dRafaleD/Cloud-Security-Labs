"""Provider-neutral policy-change review on fictional permissions."""
REQUIRED={("reader","read","report"),("auditor","read","audit")}
APPROVED=REQUIRED|{("operator","write","report")}
BASE=REQUIRED|{("operator","read","report")}

def review(before,after):
    added=after-before
    removed=before-after
    excess=after-APPROVED
    missing=REQUIRED-after
    return {"added":sorted(added),"removed":sorted(removed),
            "unapproved":sorted(excess),"missing_required":sorted(missing),
            "decision":"REVIEW" if excess or missing else "CANDIDATE"}

def main():
    write=("operator","write","report")
    read=("reader","read","report")
    audit=("auditor","read","audit")
    delete=("reader","delete","report")
    cases=[
        (REQUIRED,"CANDIDATE"),
        (REQUIRED|{write},"CANDIDATE"),
        (REQUIRED|{delete},"REVIEW"),
        ({read},"REVIEW"),
        ({audit},"REVIEW"),
        (set(),"REVIEW"),
        (BASE,"REVIEW"),
    ]
    for candidate,want in cases:
        result=review(BASE,candidate)
        assert result["decision"]==want
        print(result)
    result=review(BASE,REQUIRED|{write})
    assert result["added"]==[write]
    assert result["removed"]==[("operator","read","report")]
    assert result["missing_required"]==[]
    print("7 policy scenarios + 3 diff checks passed")

if __name__=="__main__":
    main()
