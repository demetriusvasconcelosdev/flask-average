from flask import Flask, request
from service.domain import average

app = Flask(__name__)


@app.post("/calculator_4")
def calculate():
    try:
        return {"average": average(request.get_json())}
    except ValueError as e:
        return {"error": str(e)}, 400
