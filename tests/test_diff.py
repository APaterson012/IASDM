from analyse.diff import compare

def test_new_host():
    old = {"hosts": []}
    new = {"hosts": [{"ip": "1.1.1.1", "ports": []}]}

    result = compare(old, new)
    assert any(f["type"] == "new_host" for f in result)