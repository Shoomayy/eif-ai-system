from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# =========================
# CORE SYSTEM
# =========================
from app.core.cognitive.cognitive_engine import CognitiveEngine
from app.core.autopilot import AutoPilot

# =========================
# FASTAPI APP
# =========================
app = FastAPI(
    title="Enterprise Intelligence Framework",
    version="1.0.0"
)

# =========================
# INIT SYSTEMS
# =========================
brain = CognitiveEngine()
autopilot = AutoPilot()

# =========================
# ROOT HEALTH CHECK
# =========================
@app.get("/")
def root():
    return {
        "status": "online",
        "system": "EIF AI AUTOPILOT ACTIVE"
    }

# =========================
# BRAIN ENDPOINT
# =========================
@app.post("/brain/process")
def brain_process(payload: dict):

    user_input = payload.get("input")

    if not user_input:
        return {"error": "no_input_provided"}

    return brain.process(user_input)

# =========================
# AUTOPILOT ENDPOINT (MAIN AI)
# =========================
@app.post("/autopilot")
def run_autopilot(payload: dict):

    user_input = payload.get("input")

    if not user_input:
        return {"error": "no_input_provided"}

    return autopilot.run(user_input)

# =========================
# SIMPLE DASHBOARD (FOR TESTING)
# =========================
@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():

    return """
    <html>
        <head>
            <title>EIF Dashboard</title>
        </head>
        <body style="background:#0f0f0f;color:white;font-family:Arial;padding:40px;">
            <h1>🚀 EIF AI SYSTEM</h1>

            <p>Status: <b>ONLINE</b></p>

            <button onclick="fetch('/autopilot', {
                method:'POST',
                headers:{'Content-Type':'application/json'},
                body:JSON.stringify({input:'make me a business idea'})
            }).then(r=>r.json()).then(console.log)">
                Run Autopilot
            </button>

            <p>Open browser console to see output</p>
        </body>
    </html>
    """