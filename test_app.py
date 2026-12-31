import os, tempfile
os.environ["SQLITE_PATH"] = os.path.join(tempfile.mkdtemp(), "t.db")
import engine
from app import app

def test_order():
    order = engine.required("machine learning")
    assert "ml" in order
    for n in order:
        assert all(order.index(p) < order.index(n) for p in engine.GRAPH[n])

def test_flow():
    c = app.test_client()
    user = dict(name="A", email="a@x.com", password="secret1", goal="web development")
    path = c.post("/api/login", json=user).get_json()["path"]
    assert path[0]["status"] == "ready" and path[1]["status"] == "locked"
    path = c.post("/api/quiz/var", json={"answers": [1, 2]}).get_json()["path"]
    assert path[0]["status"] == "mastered" and path[1]["status"] == "ready"
    assert c.post("/api/login", json={**user, "password": "wrong12"}).status_code == 401

if __name__ == "__main__":
    test_order(); test_flow(); print("All tests passed")
