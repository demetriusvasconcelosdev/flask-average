import os

os.environ["DATABASE"] = ":memory:"
from app import app

app.testing = True
c = app.test_client()
assert c.post("/calculator_4", json={"numbers": [1, 3]}).json["average"] == 2
assert c.post("/calculator_4", json=[]).status_code == 400
