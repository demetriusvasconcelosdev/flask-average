from flask import Flask, request

app = Flask(__name__)

from statistics import mean
from math import isfinite


@app.post("/calculator_4")
def calculate():
    data = request.get_json()
    values = data.get("numbers") if isinstance(data, dict) else data
    if (
        not isinstance(values, list)
        or not values
        or any(
            type(x) not in (float, int) or abs(x) > 1e100 or not isfinite(x)
            for x in values
        )
    ):
        return {"error": "Expected finite numbers"}, 400
    return {"average": mean(values)}
