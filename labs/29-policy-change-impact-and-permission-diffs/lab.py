"""Finite fictional IAM policy review; no cloud API or credentials."""
from itertools import product

ROLES=("reader","operator")
ACTIONS=("read","write","delete")
RESOURCES=("report","audit")

BASE={
    ("reader","read","report"),
    ("operator","read","report"),
    ("operator","write","report"),
}
DENY={("operator","write","audit")}
CANDIDATE=BASE | {
    ("reader","read","audit"),
    ("operator","write","audit"),
    ("operator","delete","report"),
}
EXPECTED_ADDITIONS={("reader","read","audit")}

def effective(allow,deny):
    universe=set(product(ROLES,ACTIONS,RESOURCES))
    return (allow & universe)-deny

def review(before,after,deny,expected):
    previous=effective(before,deny)
    current=effective(after,deny)
    added=current-previous
    removed=previous-current
    return added,removed,added-expected

def main():
    added,removed,unexpected=review(BASE,CANDIDATE,DENY,EXPECTED_ADDITIONS)
    assert added=={("reader","read","audit"),("operator","delete","report")}
    assert removed==set()
    assert unexpected=={("operator","delete","report")}
    assert ("operator","write","audit") not in effective(CANDIDATE,DENY)
    clean=BASE|EXPECTED_ADDITIONS
    assert review(BASE,clean,DENY,EXPECTED_ADDITIONS)==(EXPECTED_ADDITIONS,set(),set())
    assert review(BASE,BASE,DENY,set())==(set(),set(),set())
    reduced=BASE-{("operator","write","report")}
    assert review(BASE,reduced,DENY,set())[1]=={("operator","write","report")}
    assert effective({("unknown","read","report")},DENY)==set()
    print("New effective permissions:",sorted(added))
    print("Removed permissions:",sorted(removed))
    print("Unexpected expansion:",sorted(unexpected))
    print("8 policy diff checks passed")

if __name__=="__main__":
    main()
