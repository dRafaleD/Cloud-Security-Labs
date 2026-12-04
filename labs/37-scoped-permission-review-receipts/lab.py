import hashlib
import json

def fingerprint(grants):
    entries=set()
    for entry in grants:
        if not isinstance(entry,tuple) or len(entry)!=4 or any(not isinstance(x,str) or not x for x in entry):
            raise ValueError("invalid grant")
        entries.add(entry)
    encoded=json.dumps(sorted(entries),ensure_ascii=True,separators=(",",":")).encode()
    return hashlib.sha256(encoded).hexdigest()

if __name__=="__main__":
    a=("alice","dev","reports","read")
    b=("alice","prod","reports","read")
    assert fingerprint([a,b])==fingerprint([b,a,a])
    assert fingerprint([a])!=fingerprint([b])
    assert fingerprint([])!=fingerprint([a])
    print("3 checks passed")
