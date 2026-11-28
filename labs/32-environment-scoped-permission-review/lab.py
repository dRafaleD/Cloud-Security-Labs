"""Fictional effective-permission review. No cloud provider access."""
REQUIRED={("reader","read","reports","dev"),("auditor","read","audit","prod")}
APPROVED=REQUIRED|{("operator","write","reports","dev")}

def review(grants):
    excess=grants-APPROVED
    missing=REQUIRED-grants
    return {"excess":sorted(excess),"missing":sorted(missing),
            "decision":"REVIEW" if excess or missing else "CANDIDATE"}

def main():
    write_dev=("operator","write","reports","dev")
    write_prod=("operator","write","reports","prod")
    read_prod=("reader","read","reports","prod")
    cases=[
        (REQUIRED,"CANDIDATE"),
        (APPROVED,"CANDIDATE"),
        (REQUIRED|{write_prod},"REVIEW"),
        (REQUIRED|{write_dev,write_prod},"REVIEW"),
        (REQUIRED|{read_prod},"REVIEW"),
        (set(),"REVIEW"),
        ({("reader","read","reports","dev")},"REVIEW"),
        (REQUIRED|{("operator","write","reports","unknown")},"REVIEW"),
    ]
    for grants,want in cases:
        result=review(grants)
        assert result["decision"]==want
        print(result)
    assert review(REQUIRED|{write_prod})["excess"]==[write_prod]
    assert review(set())["missing"]==sorted(REQUIRED)
    print("8 policy scenarios + 2 review checks passed")

if __name__=="__main__":
    main()
