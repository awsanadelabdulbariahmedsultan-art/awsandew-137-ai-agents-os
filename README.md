# AWSAN DEW FOR MARKETING SERVICES - Autonomous AI Agency OS (137 AI Agents)

> **INTELLECTUAL PROPERTY & SOFTWARE OWNERSHIP NOTICE**  
> **Copyright © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.**  
> **Entity:** AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق) | **Country:** YEMEN  
> **ID:** `01010305468` | **Phone:** `00967776633003` - `00967777852433` | **Email:** `AWSAN@AIDB.LOL`

### Legal Terms
This software architecture, source code, database schemas, AI agent workflows, and operational logic are the **exclusive intellectual and software property** of **ENG.AWSAN ADEL ABDULBARI AHMED SULTAN**, developed specifically for **AWSAN DEW FOR MARKETING SERVICES**. Any unauthorized copying, reverse engineering, distribution, modification, or commercial exploitation without explicit written authorization from the owner is strictly prohibited and subject to legal accountability.

---

## System Architecture Overview
* **Central Brain (`brain_core.py`):** Unified memory backed by `customers.db`, `projects.db`, `money.db`, and a structured Markdown knowledge base (`knowledge_base/`).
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

---

## Directory Structure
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

## Quick Start
1. Copy `.env.example` to `.env` and fill in your API credentials.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the orchestrator: `python main.py`
4. Or deploy full stack with n8n via Docker: `docker-compose up -d`


---


# مؤسسة أوسان دو لخدمات التسويق (AWSAN DEW FOR MARKETING SERVICES) - نظام التشغيل الذكي للوكالة (137 وكيل ذكاء اصطناعي)

> **إشعار الملكية الفكرية والبرمجية الحصرية**  
> **جميع الحقوق محفوظة © 2026 للمهندس أوسان عادل عبدالباري أحمد سلطان (ENG.AWSAN ADEL ABDULBARI AHMED SULTAN).**  
> **الجهة المالكة:** مؤسسة أوسان دو لخدمات التسويق (AWSAN DEW FOR MARKETING SERVICES) | **الدولة:** اليمن (YEMEN)  
> **رقم الهوية:** `01010305468` | **الهاتف:** `00967776633003` - `00967777852433` | **البريد الإلكتروني:** `AWSAN@AIDB.LOL`

### الشروط القانونية وحماية الحقوق
تُعد هذه البنية البرمجية، والكود المصدري، وهياكل قواعد البيانات، وسير عمل وكلاء الذكاء الاصطناعي، والمنطق التشغيلي **ملكية فكرية وبرمجية حصرية** للمهندس **أوسان عادل عبدالباري أحمد سلطان**، وقد تم تطويرها خصيصاً لصالح **مؤسسة أوسان دو لخدمات التسويق**. يُمنع منعاً باتاً النسخ، أو الهندسة العكسية، أو التوزيع، أو التعديل، أو الاستغلال التجاري دون إذن خطي مسبق وموثق من المالك، ويعرض المخالف للمساءلة القانونية.

---

## نظرة عامة على بنية النظام (System Architecture)
* **عقل الشركة المركزي (`brain_core.py`):** ذاكرة موحدة مدعومة بقواعد البيانات (`customers.db`, `projects.db`, `money.db`) وقاعدة معرفة منظمة بصيغة Markdown داخل مجلد (`knowledge_base/`).
* **7 أقسام مستقلة (تضم 137 وكيلاً ذكياً):**
  1. **قسم المبيعات (`departments/sales_department.py`):** 22 وكيلاً (رصد نوايا الشراء، الاتصال خلال 60 ثانية، المتابعة الآلية).
  2. **قسم الصفقات (`departments/deals_department.py`):** 18 وكيلاً (تجهيز الاجتماعات، رادار مخاطر الصفقات، كتابة العروض والعقود).
  3. **قسم التسويق (`departments/marketing_department.py`):** 22 وكيلاً (تحليل الجمهور، إنتاج إعلانات الفيديو، تحريك الميزانية حسب الإيرادات).
  4. **قسم العمليات (`departments/operations_department.py`):** 20 وكيلاً (تجهيز المشاريع، رسائل الانطلاق، مراقبة المواعيد، إصدار الفواتير الفورية).
  5. **قسم الذكاء وتحليل البيانات (`departments/intelligence_department.py`):** 16 وكيلاً (سحب البيانات، توقع مغادرة العملاء، تقرير يوم الإثنين التنفيذي).
  6. **قسم خدمة العملاء (`departments/customer_department.py`):** 20 وكيلاً (دعم فني 24/7، مؤشر رضا العملاء، اكتشاف فرص البيع الإضافي).
  7. **قسم المكتب الخلفي (`departments/back_office_department.py`):** 19 وكيلاً (المزامنة المحاسبية مع QuickBooks، التحصيل، وإعداد الرواتب).
* **السيرفرات الخلفية (`servers/`):** سيرفر الإشارات (Signal Server)، سيرفر المعالجة والإنتاج (Render Server)، وسيرفر الوكلاء (Agent Server).
* **الحوكمة والإشراف البشري (Human-in-the-Loop):** قواعد صارمة لإيقاف التشغيل الآلي (`WHAT INTERRUPTS THE LOOP`) وبوابات موافقة إلزامية عبر **Slack** و **Telegram** تحت الإدارة المباشرة للمهندس **أوسان عادل عبدالباري أحمد سلطان**.

---

## هيكل مجلدات المشروع (Directory Structure)
```text
awsandew-137-ai-agents-os/
├── LICENSE                    # وثيقة الملكية الفكرية والبرمجية الحصرية
├── README.md                  # دليل التوثيق والشروط القانونية
├── .gitignore                 # قواعد الأمان لحماية ملفات المفاتيح السرية وقواعد البيانات
├── .env.example               # قالب مفاتيح الربط (API Keys) لأكثر من 35 أداة ونظاماً
├── requirements.txt           # المكتبات البرمجية المطلوبة بلغة Python
├── Dockerfile                 # إعدادات الحاوية السحابية
├── docker-compose.yml         # تشغيل النظام بالكامل مع منصة الربط n8n
├── main.py                    # ملف التشغيل الرئيسي الموحد للـ 137 وكيلاً
├── brain_core.py              # عقل الشركة المركزي وقواعد البيانات الثلاث
├── departments/               # مجلد الأقسام السبعة (137 وكيلاً)
├── servers/                   # السيرفرات الخلفية للمعالجة والإشارات
├── workflows/                 # قوالب الأتمتة الجاهزة للاستيراد في n8n
└── knowledge_base/            # وحدات قاعدة المعرفة المركزية للمؤسسة
    ├── Institution/           # ملف تعريف المؤسسة، الرؤية، والهوية الأساسية
    ├── brand/                 # نبرة الصوت والهوية البصرية للعلامة التجارية
    ├── customers/             # قائمة العملاء النشطين وتصنيفاتهم
    ├── offers/                # الباقات التسويقية، الأسعار، وقاعدة الحد الأقصى للخصم (10%)
    ├── policies/              # قواعد إيقاف الحلقة وسياسات الحوكمة
    ├── processes/             # إجراءات التشغيل القياسية (SOPs)
    ├── reporting/             # قوالب التقرير الأسبوعي (Monday Page) ومؤشرات الأداء
    └── sales-playbook/        # سيناريوهات المبيعات والرد على اعتراضات العملاء
```

---

## البدء السريع (Quick Start)
1. انسخ ملف `.env.example` إلى ملف جديد باسم `.env` وأدخل مفاتيح الربط (API Keys) الخاصة بمنصاتك.
2. ثبّت المكتبات البرمجية عبر الأمر: `pip install -r requirements.txt`
3. شغّل النظام الرئيسي عبر الأمر: `python main.py`
4. أو شغّل المنظومة الكاملة مع منصة n8n سحابياً عبر Docker: `docker-compose up -d`
