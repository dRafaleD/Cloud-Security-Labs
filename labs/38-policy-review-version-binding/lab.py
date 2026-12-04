def matches(receipt, current_version, digest):
    if not isinstance(receipt,dict) or set(receipt)!={"version","digest","approved"}:
        return False
    if type(current_version) is not int or current_version<0:
        return False
    if not isinstance(digest,str) or len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest):
        return False
    return (type(receipt["version"]) is int and receipt["version"]==current_version
            and receipt["digest"]==digest and receipt["approved"] is True)

if __name__=="__main__":
    r={"version":4,"digest":"a"*64,"approved":True}
    assert matches(r,4,"a"*64)
    assert not matches(r,5,"a"*64)
    assert not matches(r,4,"b"*64)
    assert not matches(dict(r,approved=1),4,"a"*64)
    print("4 checks passed")
