import os
import requests
from flask import Flask, render_template, jsonify

app = Flask(__name__)

HA_URL = os.environ.get("HA_URL", "").rstrip("/")
HA_TOKEN = os.environ.get("HA_TOKEN", "")
ENTITY_IDS = [e.strip() for e in os.environ.get("ENTITY_IDS", "").split(",") if e.strip()]

# In-memory cache for last known good states
state_cache = {}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/data")
def get_data():
    if not HA_URL or not HA_TOKEN or not ENTITY_IDS:
        return jsonify({"error": "Missing configuration"}), 500

    headers = {
        "Authorization": f"Bearer {HA_TOKEN}",
        "Content-Type": "application/json",
    }
    
    results = []
    try:
        response = requests.get(f"{HA_URL}/api/states", headers=headers, timeout=5)
        if response.status_code == 200:
            all_states = {s['entity_id']: s for s in response.json()}
            
            for eid in ENTITY_IDS:
                state_data = all_states.get(eid)
                
                if state_data:
                    current_state = state_data.get("state", "Unknown")
                    friendly_name = state_data.get("attributes", {}).get("friendly_name", eid)
                    unit = state_data.get("attributes", {}).get("unit_of_measurement", "")

                    # If the state is bad, try to use the cache
                    if current_state.lower() in ["unavailable", "unknown", "none"]:
                        cached = state_cache.get(eid)
                        if cached:
                            current_state = cached['state']
                            # Optionally mark it as stale/cached in the UI if needed
                    else:
                        # Update cache with valid data
                        state_cache[eid] = {
                            "state": current_state,
                            "friendly_name": friendly_name,
                            "unit": unit
                        }

                    results.append({
                        "entity_id": eid,
                        "state": current_state,
                        "friendly_name": friendly_name,
                        "unit": unit
                    })
                else:
                    # Entity not found at all in HA
                    results.append({"entity_id": eid, "state": "Not Found"})
            
            return jsonify(results)
        return jsonify({"error": f"HA API returned status {response.status_code}"}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
