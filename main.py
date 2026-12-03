"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 24/7 Live AI Agents Server
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
PHONE     : 00967776633003 - 00967777852433 | EMAIL: AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
import uvicorn
from fastapi import FastAPI, Request
from brain_core import CompanyBrain

app = FastAPI(title="AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents OS")
brain = CompanyBrain()

@app.on_event("startup")
async def startup_event():
    print(brain.generate_system_status())

@app.get("/")
def home():
    return {
        "status": "ACTIVE - 137 / 137 AI Agents Online",
        "entity": brain.company,
        "owner": brain.owner,
        "country": brain.country
    }

@app.post("/webhook/lead")
async def receive_new_lead(request: Request):
    data = await request.json()
    brain.request_human_approval("Sales (22 Agents)", "60-Second Caller", data)
    return {"status": "received", "action": "Triggered 60s callback & approval gate"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
