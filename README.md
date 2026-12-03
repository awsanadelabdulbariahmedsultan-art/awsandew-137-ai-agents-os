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





---

# AWSAN DEW FOR MARKETING SERVICES - Autonomous AI Agency OS (137 AI Agents)

## Intellectual Property & Software Ownership Notice
**Copyright © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.**

* **Owner / Architect:** ENG.AWSAN ADEL ABDULBARI AHMED SULTAN
* **Entity:** AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
* **Country:** YEMEN
* **National ID:** `01010305468`
* **Contact Phones:** `00967776633003` / `00967777852433`
* **Official Email:** `AWSAN@AIDB.LOL`

### Legal Terms
This software architecture, source code, database schemas, AI agent workflows, and operational logic are the **exclusive intellectual and software property** of **ENG.AWSAN ADEL ABDULBARI AHMED SULTAN**, developed specifically for **AWSAN DEW FOR MARKETING SERVICES**. Any unauthorized copying, reverse engineering, distribution, modification, or commercial exploitation without explicit written authorization from the owner is strictly prohibited and subject to legal accountability.

---

## System Architecture & Directory Structure

```text
awsandew-137-ai-agents-os/
├── LICENSE                    # Exclusive IP & Software Ownership Notice
├── README.md                  # System Documentation & Legal Terms
├── .gitignore                 # Security rules protecting .env and databases
├── .env.example               # API keys template for 35+ integrated tools
├── requirements.txt           # Python dependencies
├── Dockerfile                 # Container configuration
├── docker-compose.yml         # Multi-container orchestration (OS + n8n)
├── main.py                    # Main orchestrator executing the 137 AI agents
├── brain_core.py              # Central Company Brain & SQLite databases
├── departments/               # 7 Autonomous Departments (137 Agents total)
│   ├── sales_department.py        # 22 Agents (Intent Scout, 60s Caller, Follow-up)
│   ├── deals_department.py        # 18 Agents (Meeting Prep, Risk Radar, Proposals)
│   ├── marketing_department.py    # 22 Agents (Audience Mapper, Video Ads, Budget Mover)
│   ├── operations_department.py   # 20 Agents (Project Setup, Kickoff, Invoice Trigger)
│   ├── intelligence_department.py # 16 Agents (Data Puller, Churn Predictor, Monday Page)
│   ├── customer_department.py     # 20 Agents (24/7 Support, Health Score, Upsell)
│   └── backoffice_department.py   # 19 Agents (QuickBooks Sync, Collections, Payroll)
├── servers/                   # Background Signal, Render & Agent Servers
├── workflows/                 # Ready-to-import n8n JSON automation templates
└── knowledge_base/            # Central Institution Knowledge Modules
    ├── Institution/           # Institution profile, vision, and core identity
    ├── brand/                 # Brand voice, tone, and visual guidelines
    ├── customers/             # Active client list and segmentation
    ├── offers/                # Marketing packages, pricing, and 10% discount rule
    ├── policies/              # Loop interruption rules and governance policies
    ├── processes/             # Standard Operating Procedures (SOPs)
    ├── reporting/             # Executive Monday Page templates and KPIs
    └── sales-playbook/        # Objection handling and closing scripts
```

---

## Human-in-the-Loop Governance
* **Mandatory Approval Gates:** No proposal, ad budget shift, contract, or public message is executed without explicit approval via **Slack** or **Telegram** by **ENG.AWSAN ADEL ABDULBARI AHMED SULTAN**.
* **8 Loop-Interruption Triggers:** Automatic escalation when a customer requests a human, asks for >10% discount, a deal goes quiet, an unusual contract clause appears, a project runs late, a bad review is posted, an invoice is 30+ days overdue, or a new hire is ready.
* 
