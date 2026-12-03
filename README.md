# AWSAN DEW FOR MARKETING SERVICES - Autonomous AI Agency OS (137 AI Agents)

> **INTELLECTUAL PROPERTY & SOFTWARE OWNERSHIP NOTICE**  
> **Copyright © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.**  
> **Entity:** AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق) | **Country:** YEMEN  
> **ID:** `01010305468` | **Phone:** `00967776633003` - `00967777852433` | **Email:** `AWSAN@AIDB.LOL`

---


## System Architecture Overview
* **Central Brain (`brain_core.py`):** Unified memory backed by `customers.db`, `projects.db`, `money.db`, and a 24-file structured Markdown knowledge base.
* **7 Autonomous Departments (137 Agents):**
  1. **Sales (`departments/sales_department.py`):** 22 Agents
  2. **Deals (`departments/deals_department.py`):** 18 Agents
  3. **Marketing (`departments/marketing_department.py`):** 22 Agents
  4. **Operations (`departments/operations_department.py`):** 20 Agents
  5. **Intelligence (`departments/intelligence_department.py`):** 16 Agents
  6. **Customer (`departments/customer_department.py`):** 20 Agents
  7. **Back Office (`departments/back_office_department.py`):** 19 Agents
* **Background Servers (`servers/`):** Signal Server, Render Server, and Agent Server.
* **Human-in-the-Loop Governance:** Mandatory loop-interruption triggers (`WHAT INTERRUPTS THE LOOP`) and approval gates via Slack & Telegram controlled by **ENG.AWSAN ADEL ABDULBARI AHMED SULTAN**.

## Quick Start
1. Copy `.env.example` to `.env` and fill in your API credentials.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the orchestrator: `python main.py`
4. Or deploy full stack with n8n via Docker: `docker-compose up -d`
