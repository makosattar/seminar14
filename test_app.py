from app import add, subs 

def test_app():
    assert add(1, 1) == 2
def test_subs():
    assert subs(3, 2) == 1