"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON, newest first."""
import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

HERE = os.path.dirname(os.path.abspath(__file__))
JOBS = load(os.path.join(HERE, "data", "jobs.json"))

app = Flask(__name__)

@app.get("/jobs")
def jobs():
    fresher_only = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    res = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"),
                 fresher_only=fresher_only)
    return jsonify(count=len(res), jobs=res)

if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", 5000)))
