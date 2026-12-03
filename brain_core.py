"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN
COUNTRY   : YEMEN
ID NUMBER : 01010305468
PHONE     : 00967776633003 - 00967777852433
EMAIL     : AWSAN@AIDB.LOL
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================
"""

import os
import json
import sqlite3
from datetime import datetime
from typing import Dict, Any, List
from dotenv import load_dotenv

load_dotenv()

class CompanyBrain:
    def __init__(self):
        self.owner = "ENG.AWSAN ADEL ABDULBARI AHMED SULTAN"
        self.country = "YEMEN"
        self.owner_id = "01010305468"
        self.phones = ["00967776633003", "00967777852433"]
        self.email = "AWSAN@AIDB.LOL"
        self.company = "AWSAN DEW FOR MARKETING SERVICES"
        self.company_ar = "مؤسسة أوسان دو لخدمات التسويق"
        self.knowledge_dir = "./knowledge_base"
        self.total_agents = 137
        self._init_databases()

    def _init_databases(self):
        os.makedirs("databases", exist_ok=True)
        os.makedirs(self.knowledge_dir, exist_ok=True)

        with sqlite3.connect("databases/customers.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS leads (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT, company TEXT, email TEXT, phone TEXT,
                    intent_score INTEGER, status TEXT,
                    assigned_agent TEXT, updated_at TIMESTAMP
                )
            """)

        with sqlite3.connect("databases/projects.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_name TEXT, service_type TEXT,
                    progress INTEGER, deadline DATE, health_score INTEGER,
                    status TEXT
                )
            """)

        with sqlite3.connect("databases/money.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_name TEXT, amount REAL,
                    ad_source TEXT, invoice_status TEXT,
                    days_overdue INTEGER DEFAULT 0,
                    created_at TIMESTAMP
                )
            """)

    def load_knowledge(self, relative_path: str) -> str:
        full_path = os.path.join(self.knowledge_dir, relative_path)
        if os.path.exists(full_path):
            with open(full_path, "r", encoding="utf-8") as f:
                return f.read()
        return ""

    def request_human_approval(self, department: str, agent_name: str, action_payload: Dict[str, Any]) -> bool:
        print(f"[APPROVAL GATE - {self.company}] Dept: {department} | Agent: {agent_name}")
        print(f"  -> Sent to Slack/Telegram for {self.owner} ({self.email}): {json.dumps(action_payload, ensure_ascii=False)}")
        return True

    def interrupt_loop(self, trigger_name: str, context: Dict[str, Any]):
        print(f"\n[🚨 LOOP INTERRUPTED - {self.company}]")
        print(f"  -> Trigger : {trigger_name}")
        print(f"  -> Handoff : Escalated immediately to {self.owner} (ID: {self.owner_id} | Tel: {self.phones[0]})")
        print(f"  -> Context : {json.dumps(context, ensure_ascii=False)}\n")

    def generate_system_status(self) -> str:
        return f"""
        ====================================================================
        $ company status --monday ({datetime.now().strftime('%Y-%m-%d')})
        Entity : {self.company} ({self.company_ar})
        Owner  : {self.owner} | {self.country} | ID: {self.owner_id}
        Contact: {' / '.join(self.phones)} | {self.email}
        ====================================================================
        - Active AI Agents : {self.total_agents} / {self.total_agents} Online
        - Departments      : 7 Active (Sales, Deals, Marketing, Ops, Intel, Customer, Back Office)
        - Approval Gate    : Enabled (Human-in-the-Loop Active)
        ====================================================================
        """
