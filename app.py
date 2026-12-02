import os
from flask import Flask, jsonify, request
from team.agents import ResearchTeam

app = Flask(__name__)
team = ResearchTeam()

@app.route("/")
def home():
    return jsonify({
        "status": "online",
        "service": "VeriTeam Research Agent",
        "version": "1.0.0",
        "endpoints": ["/api/research", "/api/status"]
    })

@app.route("/api/status")
def status():
    return jsonify(team.get_status())

@app.route("/api/research", methods=["POST", "GET"])
def research():
    if request.method == "POST":
        data = request.get_json() or {}
        query = data.get("query", "Default Research Topic")
    else:
        query = request.args.get("query", "Default Research Topic")
    result = team.run_research(query)
    return jsonify(result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
