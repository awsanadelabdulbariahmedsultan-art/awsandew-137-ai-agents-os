# AWSAN DEW FOR MARKETING SERVICES — 137 AI Agents Operating System

> **INTELLECTUAL PROPERTY & SOFTWARE OWNERSHIP NOTICE**  
> **Copyright © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.**  
> **Entity:** AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق) | **Country:** YEMEN  
> **ID:** `01010305468` | **Phone:** `00967776633003` - `00967777852433` | **Email:** `AWSAN@AIDB.LOL`

A working agency operating system: **7 departments, 137 named agents, one shared brain, and a human approval gate that nothing external can bypass.** It is not a slide deck — every number below is produced by the code in this repository.

---

## What is actually here (v4.0)

| Claim | Where it lives | How it is proven |
|---|---|---|
| **137 agents** | `agents/registry.py` | `pytest tests/test_registry.py` |
| **7 departments** 22/18/22/20/16/20/19 | `DEPARTMENTS` in the same file | `python orchestrator.py agents` |
| **Nothing leaves without approval** | `core/approvals.py` | `tests/test_flow.py::test_gate_blocks_the_proposal_until_approved` |
| **A closed deal reaches every department** | `core/events.py` + `departments/` | `test_full_deal_to_invoice_chain` |
| **Monday page from real numbers** | `CompanyBrain.monday_payload()` | `test_monday_page_writes_a_file` |
| **30+ integrations** | `integrations/` + `.env.example` | run with no keys: everything degrades to `dry-run` |

| Department | Agents | The job |
|---|---|---|
| Sales (`SAL`) | 22 | form → scored → called in <60s → meeting booked |
| Deals (`DEA`) | 18 | meeting → proposal → contract → signature → deposit |
| Marketing (`MKT`) | 22 | closed win → winning message → video ad → budget moved by revenue |
| Operations (`OPS`) | 20 | signature → project → team → kickoff → invoice at 100% |
| Intelligence (`INT`) | 16 | attribution, forecasting, and the Monday one-pager |
| Customer (`CST`) | 20 | 24/7 support, reviews, renewals, upsell |
| Back Office (`BKO`) | 19 | invoices, QuickBooks, contract vault, blockchain proof, payroll |

## The loop, in five steps

```text
1. LEAD      lead.captured → SAL-09 scores 95/100 → SAL-11 calls in 12s → SAL-15 books
2. DEAL      DEA-07 proposal  🔒 owner  →  DEA-09 contract  🔒 owner  →  signed
3. WIN       deal.closed_won → Marketing + Operations + Customer + Back Office at once
4. DELIVER   OPS-02 project #1 → team, kickoff, 14-day timeline → OPS-16 invoice 🔒 owner
5. REPORT    payment.received → attribution → Monday page 07:00 to Telegram
```

`🔒 owner` marks a hard stop. The action function is never called by an agent; it is called by `gate.approve()` after you decide.

## Quick start (no API keys needed)

```bash
pip install -r requirements.txt
cp .env.example .env          # DRY_RUN=1 is the default
python orchestrator.py demo --fresh
python orchestrator.py serve  # → http://localhost:8000/dashboard
```

The demo replays the whole video scenario and prints every agent that touched the deal, then the Monday page.

## The operations dashboard

`GET /dashboard` — a live Arabic console:

- 137 agents grouped under their 7 departments, each with its trigger and whether it needs your approval
- the pending-approval queue with **موافقة وتنفيذ** / **رفض** buttons that execute for real
- the live event stream (every agent action, timestamped)
- the Monday page rendered from `databases/`

## API

| Method | Route | Purpose |
|---|---|---|
| GET | `/` | health + owner |
| GET | `/api/status` | agents, departments, pending approvals |
| GET | `/api/agents?department=sales` | full roster |
| GET | `/api/events?limit=60` | event stream |
| GET | `/api/approvals` | pending + decision history |
| POST | `/api/approvals/{id}/approve` | execute the gated action (once) |
| POST | `/api/approvals/{id}/reject` | block it permanently |
| GET | `/api/monday` | Monday page (markdown + numbers) |
| POST | `/webhook/lead` | new lead from site / ads / WhatsApp |
| POST | `/webhook/stripe` | payment confirmed |
| POST | `/api/demo/lead` | replay the scenario from the dashboard |

Set `AWSAN_ADMIN_TOKEN` to require the `x-admin-token` header on approve/reject.

## Repository map

```text
agents/registry.py          the only source of truth for 137 agents
core/db.py                  sqlite schema (company, customers, projects, money)
core/events.py              publish/subscribe + persisted event log
core/approvals.py           the human gate
core/runtime.py             wiring + all gated actions
core/scheduler.py           Monday 07:00, overdue 08:00, budget Monday 04:00
brain_core.py               company brain + Monday page
departments/                7 departments, real handlers
integrations/               Claude, ElevenLabs, Higgsfield, Stripe, HubSpot, Cal.com, Telegram
dashboard/index.html        live operations console
main.py                     FastAPI app
orchestrator.py             demo / status / agents / monday / serve
tests/                      12 tests
knowledge_base/             prices, clients, policies, SOPs, sales playbook
docs/ARCHITECTURE.md        how it works
docs/VIDEO_TO_CODE_MAP.md   every sentence of the video → file → proof
```

## Configuration

| Variable | Default | Meaning |
|---|---|---|
| `DRY_RUN` | `1` | every external call simulated; `0` uses the real APIs |
| `AWSAN_DB_DIR` | `databases` | where sqlite lives |
| `AWSAN_ADMIN_TOKEN` | empty | protects approve/reject |
| `TELEGRAM_BOT_TOKEN` + `TELEGRAM_CHAT_ID` | empty | owner alerts |
| `ANTHROPIC_API_KEY` | empty | Claude writing/scoring |
| `ELEVENLABS_API_KEY` + `ELEVENLABS_AGENT_ID` | empty | the 60-second caller |
| `HIGGSFIELD_API_KEY` | empty | video ads |
| `STRIPE_SECRET_KEY` | empty | invoices and deposits |
| `HUBSPOT_ACCESS_TOKEN` / `CALCOM_API_KEY` | empty | CRM and booking |

Every adapter is honest about its mode: the agent log shows `(dry-run)` or `(live)`.

## Tests

```bash
pytest -q     # 12 passed
```

They cover the 137 count and distribution, the gate blocking before approval, rejection never executing, the full deal→invoice chain, the bad-review interruption, and the Monday page.

## What this repository does **not** claim

- It does not hire, fire or pay anyone without your approval.
- It does not claim 10,000,000 agents, "fully autonomous revenue", or guaranteed results.
- It does not fake third-party integrations: without keys they run in dry-run and say so.

---
---

# النسخة العربية

> **إشعار الملكية الفكرية والبرمجية الحصرية**  
> **جميع الحقوق محفوظة © 2026 للمهندس أوسان عادل عبدالباري أحمد سلطان.**  
> **الجهة المالكة:** مؤسسة أوسان دو لخدمات التسويق | **الدولة:** اليمن | **رقم الهوية:** `01010305468`  
> **الهاتف:** `00967776633003` - `00967777852433` | **البريد:** `AWSAN@AIDB.LOL`

## ما هذا المشروع

نظام تشغيل فعلي لوكالة تسويق: **7 أقسام، 137 وكيلاً مسمّى، عقل مركزي واحد، وبوابة موافقة بشرية لا يمكن لأي وكيل تجاوزها.** كل رقم في هذا الملف يُنتجه الكود الموجود هنا، وليس نصاً تسويقياً.

| القسم | الوكلاء | الوظيفة |
|---|---|---|
| المبيعات | 22 | نموذج → تقييم → اتصال خلال 60 ثانية → حجز اجتماع |
| الصفقات | 18 | اجتماع → عرض → عقد → توقيع → دفعة مقدمة |
| التسويق | 22 | صفقة مغلقة → الرسالة الرابحة → إعلان فيديو → ميزانية حسب الإيراد |
| العمليات | 20 | توقيع → مشروع → فريق → انطلاق → فاتورة عند 100% |
| الذكاء | 16 | إسناد الإيراد، التوقعات، تقرير الإثنين |
| خدمة العملاء | 20 | دعم 24/7، تقييمات، تجديد، بيع إضافي |
| المكتب الخلفي | 19 | فواتير، QuickBooks، خزنة عقود، توثيق، رواتب |

## البدء السريع (بدون أي مفاتيح API)

```bash
pip install -r requirements.txt
cp .env.example .env          # DRY_RUN=1 افتراضياً
python orchestrator.py demo --fresh
python orchestrator.py serve  # ثم افتح http://localhost:8000/dashboard
```

## ما تم إصلاحه في هذا الإصدار

1. **السجل الحقيقي:** أُنشئ `agents/registry.py` بـ137 وكيلاً مسمّى؛ قبل ذلك كان العدد رقماً في الـREADME فقط.
2. **ناقل أحداث:** الأقسام لم تعد معزولة؛ الصفقة المغلقة تصل للتسويق والعمليات والعملاء والمكتب الخلفي في نفس اللحظة.
3. **بوابة موافقة فعلية:** كانت `request_human_approval` تُرجع `True` دائماً ولا توقف شيئاً. الآن كل إجراء محمي يُخزَّن `pending` ولا يُنفَّذ إلا بـ`approve()` مرة واحدة.
4. **رابط تيليجرام:** كان `https://telegram.org{token}/sendMessage` (خطأ) وأصبح `https://api.telegram.org/bot{token}/sendMessage`.
5. **تقرير الإثنين:** كان نصاً ثابتاً؛ الآن يُحسب من `money.db` و`projects.db` و`approvals`.
6. **لوحة تشغيل حيّة:** تعرض 137 وكيلاً، وقائمة الموافقات، وسجل الأحداث.
7. **ادعاء «10,000,000 وكيل»** في صفحة الهبوط حُذف واستُبدل بالرقم الحقيقي 137.
8. **`N8N_HOST`** كان `://awsandew.com` وأصبح صحيحاً، ونقطة RPC في محقق الدفع صُحّحت إلى `polygon-rpc.com`.

## الحوكمة

- 21 إجراءً يتطلب اعتماد المالك صراحة (عروض، عقود، إعلانات، ميزانيات، فواتير، عروض إنقاذ).
- 78 إجراءً تلقائي داخلي، و43 مهمة مجدولة.
- الاستثناء الوحيد: الرد على عميل ملأ النموذج بنفسه، لأنه موافقة صريحة على التواصل.
- كل قرار يُسجَّل في `approvals` مع من قرر ومتى والنتيجة.

## التوثيق

- `docs/ARCHITECTURE.md` — كيف يعمل النظام طبقة بطبقة.
- `docs/VIDEO_TO_CODE_MAP.md` — كل جملة في الفيديو مقابل الملف والدالة والاختبار.
