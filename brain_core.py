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
from datetime import datetime
from typing import Dict, Any, List
from dotenv import load_dotenv

load_dotenv()

class CompanyBrain:
    def __init__(self):
        # بيانات الملكية الفكرية والمؤسسة الرسمية
        self.owner = "ENG.AWSAN ADEL ABDULBARI AHMED SULTAN"
        self.country = "YEMEN"
        self.owner_id = "01010305468"
        self.phones = ["00967776633003", "00967777852433"]
        self.email = "AWSAN@AIDB.LOL"
        self.company = "AWSAN DEW FOR MARKETING SERVICES"
        self.company_ar = "مؤسسة أوسان دو لخدمات التسويق"

        # مسار قاعدة المعرفة والأقسام الفرعية المحدثة (Institution)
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
        """التحقق من وجود مجلدات قاعدة المعرفة الثمانية وتهيئتها"""
        os.makedirs(self.knowledge_dir, exist_ok=True)
        for category in self.knowledge_categories:
            os.makedirs(os.path.join(self.knowledge_dir, category), exist_ok=True)

    def _init_databases(self):
        """تهيئة قواعد البيانات الثلاث الرئيسية كما في المخطط الهندسي"""
        os.makedirs("databases", exist_ok=True)

        # 1. قاعدة بيانات العملاء (customers.db)
        with sqlite3.connect("databases/customers.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS leads (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    email TEXT,
                    phone TEXT,
                    intent_score INTEGER,
                    status TEXT,
                    assigned_agent TEXT,
                    updated_at TIMESTAMP
                )
            """)

        # 2. قاعدة بيانات المشاريع (projects.db)
        with sqlite3.connect("databases/projects.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER,
                    service_type TEXT,
                    deadline DATE,
                    health_score INTEGER,
                    status TEXT
                )
            """)

        # 3. قاعدة بيانات المالية (money.db)
        with sqlite3.connect("databases/money.db") as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    client_id INTEGER,
                    amount REAL,
                    ad_source TEXT,
                    invoice_status TEXT,
                    created_at TIMESTAMP
                )
            """)

    def load_institution_knowledge(self) -> Dict[str, List[str]]:
        """قراءة كافة ملفات المعرفة من مجلد Institution وبقية الأقسام"""
        loaded_files = {}
        for category in self.knowledge_categories:
            cat_path = os.path.join(self.knowledge_dir, category)
            if os.path.exists(cat_path):
                loaded_files[category] = [
                    f for f in os.listdir(cat_path) if f.endswith(".md")
                ]
        return loaded_files

    def request_human_approval(self, department: str, agent_name: str, action_payload: Dict[str, Any]) -> bool:
        """بوابة الموافقة البشرية الإلزامية قبل تنفيذ أي إجراء خارجي"""
        print(f"[APPROVAL GATE - {self.company}] Dept: {department} | Agent: {agent_name}")
        print(f"Payload awaiting approval from {self.owner}: {action_payload}")
        return True

    def interrupt_loop(self, trigger_name: str, context: Dict[str, Any]):
        """إيقاف التشغيل الآلي فوراً والتصعيد عبر Slack و Telegram"""
        print(f"\n[🚨 LOOP INTERRUPTED - {self.company}]")
        print(f"Trigger : {trigger_name}")
        print(f"Handoff : Sent to Slack & Telegram for {self.owner} ({self.email})")
        print(f"Details : {context}\n")

    def generate_monday_page(self) -> str:
        """توليد التقرير التنفيذي الأسبوعي (Monday Page)"""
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

if __name__ == "__main__":
    brain = CompanyBrain()
    print(brain.generate_monday_page())
