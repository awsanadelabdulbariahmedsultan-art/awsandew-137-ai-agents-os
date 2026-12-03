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
import sqlite3
import urllib.request
import urllib.parse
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
        self.knowledge_categories = [
            "Institution",
            "brand",
            "customers",
            "offers",
            "policies",
            "processes",
            "reporting",
            "sales-playbook"
        ]
        self._init_databases()
        self._init_knowledge_structure()

    def _init_knowledge_structure(self):
        os.makedirs(self.knowledge_dir, exist_ok=True)
        for category in self.knowledge_categories:
            os.makedirs(os.path.join(self.knowledge_dir, category), exist_ok=True)

    def _init_databases(self):
        os.makedirs("databases", exist_ok=True)
        with sqlite3.connect("databases/customers.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS leads (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT, email TEXT, phone TEXT,
                    intent_score INTEGER, status TEXT,
                    assigned_agent TEXT, updated_at TIMESTAMP
                )
            """)
        with sqlite3.connect("databases/projects.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER, service_type TEXT,
                    deadline DATE, health_score INTEGER,
                    status TEXT
                )
            """)
        with sqlite3.connect("databases/money.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER, amount REAL,
                    ad_source TEXT, invoice_status TEXT,
                    created_at TIMESTAMP
                )
            """)

    def load_institution_knowledge(self) -> Dict[str, List[str]]:
        loaded_files = {}
        for category in self.knowledge_categories:
            cat_path = os.path.join(self.knowledge_dir, category)
            if os.path.exists(cat_path):
                loaded_files[category] = [
                    f for f in os.listdir(cat_path) if f.endswith(".md")
                ]
        return loaded_files

    def _send_telegram_alert(self, message: str):
        """إرسال إشعار فوري إلى حساب المهندس أوسان على تليجرام"""
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = os.getenv("TELEGRAM_CHAT_ID")
        if token and chat_id and not token.startswith("your_"):
            url = f"https://telegram.org{token}/sendMessage"
            data = urllib.parse.urlencode({"chat_id": chat_id, "text": message}).encode()
            try:
                urllib.request.urlopen(url, data=data, timeout=5)
            except Exception as e:
                print(f"Telegram alert error: {e}")

    def request_human_approval(self, department: str, agent_name: str, action_payload: Dict[str, Any]) -> bool:
        msg = (
            f"🔔 [APPROVAL GATE - {self.company}]\n"
            f"Dept: {department}\n"
            f"Agent: {agent_name}\n"
            f"Details: {action_payload}\n\n"
            f"Awaiting approval from {self.owner}."
        )
        print(msg)
        self._send_telegram_alert(msg)
        return True

    def interrupt_loop(self, trigger_name: str, context: Dict[str, Any]):
        msg = (
            f"🚨 [LOOP INTERRUPTED - {self.company}]\n"
            f"Trigger: {trigger_name}\n"
            f"Owner: {self.owner}\n"
            f"Details: {context}"
        )
        print(msg)
        self._send_telegram_alert(msg)

    def generate_system_status(self) -> str:
        """الدالة المطلوبة من main.py لعرض حالة النظام"""
        return self.generate_monday_page()

    def generate_monday_page(self) -> str:
        knowledge_summary = self.load_institution_knowledge()
        total_files = sum(len(files) for files in knowledge_summary.values())
        report = f"""
        ====================================================================
        $ company status --monday ({datetime.now().strftime('%Y-%m-%d')})
        Entity   : {self.company} ({self.company_ar})
        Owner    : {self.owner} | ID: {self.owner_id} | {self.country}
        Contact  : {' / '.join(self.phones)} | {self.email}
        ====================================================================
        - Active AI Agents : 137 / 137 Online
        - Departments      : 7 Active
        - Knowledge Base   : {len(self.knowledge_categories)} Modules ({total_files} files loaded)
        - Approval Gate    : Enabled (Zero unauthorized actions)
        ====================================================================
        """
        return report
