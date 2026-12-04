"""
================================================================================
PROJECT   : AWSAN DEW FOR MARKETING SERVICES - 137 AI Agents Operating System
MODULE    : Agent Registry (single source of truth for all 137 agents)
ENTITY    : AWSAN DEW FOR MARKETING SERVICES (مؤسسة أوسان دو لخدمات التسويق)
IP OWNER  : ENG.AWSAN ADEL ABDULBARI AHMED SULTAN | YEMEN | ID.01010305468
COPYRIGHT : © 2026 ENG.AWSAN ADEL ABDULBARI AHMED SULTAN. All Rights Reserved.
================================================================================

Every number in this repo derives from this file. If an agent is not listed here,
it does not exist. Counts: 22 + 18 + 22 + 20 + 16 + 20 + 19 = 137.
"""

from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple

DEPARTMENTS: Dict[str, Dict[str, object]] = {
    "sales": {
        "name_en": "Sales", "name_ar": "المبيعات", "prefix": "SAL", "count": 22,
        "color": "#3b82f6",
        "mission": "Turn every inbound signal into a booked meeting in under 60 seconds.",
        "mission_ar": "تحويل كل إشارة واردة إلى اجتماع محجوز في أقل من 60 ثانية.",
    },
    "deals": {
        "name_en": "Deals", "name_ar": "الصفقات", "prefix": "DEA", "count": 18,
        "color": "#8b5cf6",
        "mission": "Move a booked meeting to a signed contract without leaking margin.",
        "mission_ar": "نقل الاجتماع المحجوز إلى عقد موقّع دون تسريب هامش الربح.",
    },
    "marketing": {
        "name_en": "Marketing", "name_ar": "التسويق", "prefix": "MKT", "count": 22,
        "color": "#f59e0b",
        "mission": "Turn closed deals into the next campaign, then move budget to what earns.",
        "mission_ar": "تحويل الصفقات المغلقة إلى الحملة التالية، ثم تحريك الميزانية نحو ما يربح.",
    },
    "operations": {
        "name_en": "Operations", "name_ar": "العمليات", "prefix": "OPS", "count": 20,
        "color": "#10b981",
        "mission": "A signature becomes a running project, and a finished job becomes an invoice.",
        "mission_ar": "التوقيع يتحول إلى مشروع قائم، والعمل المنجز يتحول إلى فاتورة.",
    },
    "intelligence": {
        "name_en": "Intelligence", "name_ar": "الذكاء والتحليل", "prefix": "INT", "count": 16,
        "color": "#06b6d4",
        "mission": "One page every Monday: where the money came from, what is at risk, what to do next.",
        "mission_ar": "صفحة واحدة كل إثنين: من أين جاء المال، ما المعرض للخطر، وما الخطوة التالية.",
    },
    "customer": {
        "name_en": "Customer", "name_ar": "خدمة العملاء", "prefix": "CST", "count": 20,
        "color": "#ec4899",
        "mission": "Keep the client alive, happy and buying more, 24/7.",
        "mission_ar": "إبقاء العميل حياً وراضياً ويشتري أكثر، على مدار الساعة.",
    },
    "back_office": {
        "name_en": "Back Office", "name_ar": "المكتب الخلفي", "prefix": "BKO", "count": 19,
        "color": "#94a3b8",
        "mission": "Books closed, contracts vaulted, payroll and compliance untouched by humans.",
        "mission_ar": "دفاتر مغلقة، عقود محفوظة، ورواتب وامتثال بلا تدخل بشري.",
    },
}


@dataclass(frozen=True)
class Agent:
    id: str
    name_en: str
    name_ar: str
    department: str
    duty: str
    trigger: str
    tools: Tuple[str, ...]
    approval: str  # auto | owner | none
    kpi: str

    def to_dict(self) -> dict:
        d = asdict(self)
        d["tools"] = list(self.tools)
        return d


# (name_en, name_ar, duty, trigger, tools, approval, kpi)
_SALES = [
    ("Lead Intake Listener", "مستمع استقبال العملاء", "Watches form, WhatsApp and ad inboxes for new leads", "lead.captured", "n8n,whatsapp,meta_ads", "auto", "0 leads unanswered > 5 min"),
    ("Form to Lead Parser", "محوّل النموذج إلى عميل", "Parses form payloads into a normalized lead record", "lead.captured", "n8n", "auto", "100% field completeness"),
    ("Contact Validator", "مدقّق بيانات التواصل", "Validates phone and email before any dial happens", "lead.parsed", "twilio", "auto", "> 97% valid contacts"),
    ("Duplicate Merger", "دامج التكرار", "Merges the same person arriving from ads, site and referrals", "lead.parsed", "hubspot", "auto", "< 2% duplicates"),
    ("Firmographic Enricher", "مُثري بيانات الشركات", "Adds company size, industry and stack from public data", "lead.parsed", "clay,hubspot", "auto", "> 80% enriched"),
    ("Website Intent Scanner", "ماسح نوايا الموقع", "Scores live session behaviour (pricing, case studies, repeat visits)", "session.ping", "analytics", "auto", "signal captured < 3s"),
    ("Pricing Page Watcher", "مراقب صفحة الأسعار", "Fires a hot signal the moment a lead opens pricing", "session.ping", "analytics", "auto", "0 missed pricing views"),
    ("Case Study Reader", "قارئ دراسات الحالة", "Detects proof-seeking behaviour and tags the matching case study", "session.ping", "analytics", "auto", "match > 90%"),
    ("Intent Scorer", "مُقيّم نية الشراء", "Computes 0-100 intent score from behaviour and firmographics", "lead.parsed", "claude", "auto", "precision > 75%"),
    ("Hot Lead Router", "موجّه العملاء الساخنين", "Routes HOT leads to the caller and the owner instantly", "lead.scored", "n8n,telegram", "auto", "< 2s routing"),
    ("60-Second Caller", "المتصل خلال 60 ثانية", "Calls the inbound lead with the ElevenLabs voice agent and books the meeting", "lead.hot", "elevenlabs,calcom", "auto", "first ring < 60s"),
    ("Call Transcriber", "مُفرّغ المكالمات", "Transcribes the call and extracts objections and next step", "call.completed", "elevenlabs,claude", "auto", "> 95% transcript coverage"),
    ("Voicemail Dropper", "مُرسل الرسائل الصوتية", "Leaves a branded voice note when nobody answers", "call.no_answer", "elevenlabs,twilio", "auto", "callback rate > 20%"),
    ("WhatsApp First Touch", "أول تواصل واتساب", "Sends the Arabic/English WhatsApp opener within one minute", "call.no_answer", "whatsapp", "auto", "reply rate > 35%"),
    ("Meeting Booker", "حاجز الاجتماعات", "Books the 30-minute discovery slot and syncs the calendar", "call.completed", "calcom,hubspot", "auto", "booking rate > 40%"),
    ("No-Show Rescuer", "منقذ المواعيد الفائتة", "Re-books no-shows within 15 minutes with two new slots", "meeting.no_show", "calcom,whatsapp", "auto", "recovery > 30%"),
    ("Cadence Builder", "باني تتابع التواصل", "Builds the 10-day multi-channel cadence for not-ready leads", "lead.cold", "claude,n8n", "auto", "cadence live < 1h"),
    ("Follow-Up Writer", "كاتب المتابعات", "Writes Day 2 email, Day 5 WhatsApp and Day 10 scarcity email", "cadence.step", "claude", "auto", "reply rate > 12%"),
    ("Objection Handler", "معالج الاعتراضات", "Answers price, agency and timing objections from the playbook", "objection.detected", "claude", "auto", "objection resolved > 60%"),
    ("Proposal Request Trigger", "مُشغّل طلب العرض", "Hands a qualified lead to the Deals desk with a full dossier", "lead.qualified", "hubspot", "auto", "0 qualified leads dropped"),
    ("CRM Hygiene Agent", "منظّف بيانات CRM", "Keeps HubSpot stages, owners and fields honest", "cron:0 2 * * *", "hubspot", "auto", "0 stale records"),
    ("Daily Lead Standup", "تقرير العملاء اليومي", "Posts the morning lead board: new, called, booked, cold", "cron:0 7 * * *", "telegram", "none", "posted before 07:05"),
]

_DEALS = [
    ("Deal Desk Router", "موجّه مكتب الصفقات", "Opens a deal and assigns the right owner and stage", "lead.qualified", "hubspot", "auto", "0 unassigned deals"),
    ("Dossier Builder", "باني ملف الشركة", "Builds the company dossier from LinkedIn, HubSpot and the web", "deal.opened", "clay,hubspot", "auto", "dossier < 3 min"),
    ("Stakeholder Mapper", "مخطط أصحاب القرار", "Maps economic buyer, champion and blocker", "deal.opened", "claude,linkedin", "auto", "map completeness > 80%"),
    ("Meeting Prep Brief", "موجز تحضير الاجتماع", "Produces the one-page pre-meeting brief and three questions", "meeting.booked", "claude", "auto", "brief 1h before"),
    ("Live Meeting Coach", "مدرب الاجتماع المباشر", "Feeds real-time objection handling during the call", "meeting.started", "claude", "auto", "coach latency < 5s"),
    ("Discovery Note Scribe", "كاتب ملاحظات الاستكشاف", "Writes structured discovery notes and next steps", "meeting.ended", "claude,hubspot", "auto", "notes within 10 min"),
    ("Proposal Writer", "كاتب العروض", "Drafts the proposal from the pricing policy, never from scratch", "deal.qualified", "claude,pandadoc", "owner", "proposal < 24h"),
    ("Pricing Guardrail", "حارس سياسة التسعير", "Blocks any discount above 10% before it reaches the client", "deal.qualified", "internal", "owner", "0 margin leaks"),
    ("Contract Drafter", "صائغ العقود", "Generates the contract from the approved proposal", "proposal.approved", "pandadoc", "owner", "draft < 15 min"),
    ("Clause Reviewer", "مراجع بنود العقد", "Flags unusual clauses for legal review", "contract.drafted", "claude", "owner", "0 unusual clauses unsigned"),
    ("Signature Chaser", "متابع التوقيعات", "Chases signature every 24h until signed", "contract.sent", "pandadoc,whatsapp", "auto", "signature < 72h"),
    ("Deposit Collector", "محصّل الدفعة المقدمة", "Collects the deposit and confirms it in money.db", "contract.signed", "stripe", "auto", "deposit < 24h"),
    ("Deal Risk Radar", "رادار مخاطر الصفقة", "Scores deal risk from silence, stage age and stakeholder count", "cron:0 8 * * *", "claude", "none", "risk flagged same day"),
    ("Stall Detector", "كاشف توقف الصفقة", "Interrupts the loop when a deal goes quiet for 9 days", "cron:0 9 * * *", "n8n", "none", "0 silent deals > 9d"),
    ("Competitive Counter", "معالج المنافسين", "Builds the counter-narrative against the current agency", "objection.competitor", "claude", "auto", "win rate vs competitor > 50%"),
    ("Discount Escalator", "مُصعّد طلب الخصم", "Escalates any discount request above the rule to the owner", "discount.requested", "telegram", "owner", "escalated < 60s"),
    ("Closed-Won Broadcaster", "مُعلن الصفقة الرابحة", "Announces the win to Marketing, Operations and Back Office at once", "deal.closed_won", "internal", "auto", "0 departments missed"),
    ("Closed-Lost Debrief", "مُحلل الصفقة الخاسرة", "Writes the loss reason and feeds the objection library", "deal.closed_lost", "claude", "auto", "debrief < 1h"),
]

_MARKETING = [
    ("Audience Mapper", "مخطط الجمهور", "Rebuilds the ideal audience from the clients who actually paid", "deal.closed_won", "claude,meta_ads", "auto", "audience refreshed weekly"),
    ("Competitor Spy", "راصد المنافسين", "Tracks competitor ads, offers and landing pages", "cron:0 6 * * *", "meta_ads,apify", "none", "scan daily"),
    ("Win/Loss Message Miner", "مستخرج رسائل النجاح", "Finds the exact message the best clients responded to", "deal.closed_won", "claude", "auto", "3 winning angles per win"),
    ("Hook Generator", "مولّد الخطّافات", "Writes 12 hooks per angle and ranks the top 3", "campaign.brief", "claude", "auto", "top-3 ready < 10 min"),
    ("Offer Angle Tester", "مختبِر زوايا العرض", "Scores angles on pain, proof and price sensitivity", "campaign.brief", "claude", "auto", "CTR lift > 15%"),
    ("Ad Copy Writer", "كاتب نصوص الإعلان", "Writes platform-native copy for every channel", "campaign.brief", "claude", "auto", "copy in brand voice 100%"),
    ("Video Ad Director", "مخرج إعلانات الفيديو", "Turns the winning hook into a 15-30s video ad", "campaign.brief", "higgsfield", "owner", "3 ads < 5 min"),
    ("Voiceover Producer", "منتج التعليق الصوتي", "Records the Arabic/English voiceover for the ad", "campaign.brief", "elevenlabs", "auto", "voice synced to cut"),
    ("Creative QA", "مدقق الإبداع", "Checks captions, claims and brand safety before launch", "creative.ready", "claude", "owner", "0 rejected ads"),
    ("A/B Test Planner", "مخطط اختبارات A/B", "Designs the test matrix and the stopping rule", "creative.ready", "internal", "auto", "1 test per campaign"),
    ("Meta Campaign Launcher", "مُشغّل حملات ميتا", "Launches and pauses Meta campaigns", "campaign.approved", "meta_ads", "owner", "launch < 1h"),
    ("Google Search Launcher", "مُشغّل بحث جوجل", "Launches search campaigns on buying keywords", "campaign.approved", "google_ads", "owner", "launch < 1h"),
    ("TikTok Launcher", "مُشغّل تيك توك", "Launches TikTok creatives built for cold traffic", "campaign.approved", "tiktok_ads", "owner", "launch < 1h"),
    ("LinkedIn Launcher", "مُشغّل لينكدإن", "Launches B2B campaigns against the mapped stakeholder roles", "campaign.approved", "linkedin", "owner", "launch < 1h"),
    ("X and Snap Launcher", "مُشغّل X وسناب", "Launches X and Snapchat placements", "campaign.approved", "x_ads,snapchat_ads", "owner", "launch < 1h"),
    ("Landing Page Copy Agent", "كاتب صفحة الهبوط", "Writes the landing page that matches the live ad promise", "campaign.approved", "claude", "auto", "message match 100%"),
    ("SEO Cluster Builder", "باني عناقيد SEO", "Builds topic clusters around the money keywords", "cron:0 5 * * 1", "claude", "auto", "1 cluster per week"),
    ("Content Calendar Agent", "وكيل تقويم المحتوى", "Fills the 30-day calendar across all channels", "cron:0 5 * * 1", "claude", "auto", "calendar 30 days ahead"),
    ("Newsletter Agent", "وكيل النشرة البريدية", "Writes and schedules the client newsletter", "cron:0 9 * * 3", "claude,gmail", "owner", "open rate > 35%"),
    ("Attribution Tracker", "متتبع الإسناد", "Ties every dollar to the campaign and creative that produced it", "payment.received", "bigquery,stripe", "none", "100% attributed"),
    ("Budget Mover", "محرّك الميزانية بالإيراد", "Moves weekly budget toward revenue, not clicks", "cron:0 4 * * 1", "meta_ads,google_ads", "owner", "ROAS up week over week"),
    ("Weekly Creative Report", "تقرير الإبداع الأسبوعي", "One page on what creative earned and what died", "cron:0 8 * * 1", "claude", "none", "delivered Monday 08:00"),
]

_OPERATIONS = [
    ("Contract Intake", "مستقبل العقود", "Reads the signed contract and creates the project record", "contract.signed", "pandadoc", "auto", "intake < 5 min"),
    ("Project Scaffolder", "باني المشاريع", "Creates the Asana project with the 5 standard stages", "contract.signed", "asana", "auto", "project < 48h SLA"),
    ("Team Assigner", "موزّع الفريق", "Assigns designer, media buyer and account manager", "project.created", "asana", "auto", "0 unassigned tasks"),
    ("Kickoff Email Builder", "باني رسالة الانطلاق", "Sends the client kickoff with dates and owners", "project.created", "gmail", "auto", "kickoff < 48h"),
    ("Client Portal Inviter", "مدعو بوابة العميل", "Invites the client to the portal and the shared calendar", "project.created", "notion", "auto", "invite accepted > 90%"),
    ("Timeline Planner", "مخطط الجدول الزمني", "Plans the 14-day delivery timeline backwards from launch", "project.created", "asana", "auto", "timeline realistic"),
    ("Task Auto-Assigner", "موزّع المهام", "Converts the plan into dated, owned tasks", "project.created", "asana,n8n", "auto", "tasks < 10 min"),
    ("Deadline Watcher", "مراقب المواعيد", "Watches every deadline and escalates the first day late", "cron:0 8 * * *", "asana", "none", "0 silent delays"),
    ("Blocker Escalator", "مُصعّد العوائق", "Interrupts the loop when a task is blocked more than 24h", "task.blocked", "telegram", "none", "unblock < 24h"),
    ("Daily Standup Bot", "بوت الاجتماع اليومي", "Posts the team standup and the day's critical path", "cron:0 8 * * *", "slack", "none", "posted daily"),
    ("Deliverable QA", "مدقق التسليمات", "Runs the launch checklist before anything ships", "deliverable.ready", "claude", "auto", "0 QA failures"),
    ("Client Update Writer", "كاتب تحديثات العميل", "Writes the weekly client progress note", "cron:0 10 * * 4", "claude", "auto", "sent every Thursday"),
    ("Revision Triage", "فرز طلبات التعديل", "Separates in-scope revisions from paid change orders", "revision.requested", "claude", "auto", "scope leak 0"),
    ("Milestone Approver", "مُعتمد المراحل", "Approves each stage gate and unlocks the next", "stage.completed", "asana", "auto", "stage gate enforced"),
    ("Launch Readiness Check", "فحص جاهزية الإطلاق", "Checks tracking, creatives, budget and approvals before launch", "stage.launch", "n8n", "auto", "0 blocked launches"),
    ("Invoice Trigger", "مُشغّل الفواتير", "Issues the invoice the moment the job hits 100%", "project.completed", "stripe", "owner", "invoice < 1h from completion"),
    ("Payment Reminder", "مُذكّر الدفع", "Reminds before and after the due date", "cron:0 9 * * *", "stripe,whatsapp", "auto", "DSO < 15 days"),
    ("Handover Agent", "وكيل التسليم", "Hands the live client to Customer with full context", "project.completed", "internal", "auto", "0 context lost"),
    ("Post-Launch Retro", "مراجعة ما بعد الإطلاق", "Writes what worked and what to change next time", "project.completed", "claude", "none", "retro < 48h"),
    ("Utilization Reporter", "تقرير استغلال الفريق", "Reports team load and capacity risk", "cron:0 7 * * 1", "asana", "none", "overload flagged weekly"),
]

_INTELLIGENCE = [
    ("Data Puller", "ساحب البيانات", "Pulls revenue, leads, projects and hours into the warehouse", "cron:0 3 * * *", "bigquery,stripe", "none", "fresh data daily"),
    ("Revenue Attribution Clerk", "كاتب إسناد الإيراد", "Attributes every invoice to a campaign and a channel", "payment.received", "bigquery", "none", "100% attributed"),
    ("Cashflow Forecaster", "متنبئ التدفق النقدي", "Forecasts 8-week cash from signed and pipeline deals", "cron:0 6 * * 1", "internal", "none", "forecast error < 15%"),
    ("Churn Predictor", "متنبئ مغادرة العملاء", "Scores churn risk from engagement and support signals", "cron:0 6 * * 1", "claude", "none", "catch 80% of churn"),
    ("At-Risk Client Detector", "كاشف العملاء المعرضين للخطر", "Flags clients with falling results or silence", "cron:0 6 * * *", "claude", "none", "flag before renewal"),
    ("Pipeline Forecaster", "متنبئ خط الصفقات", "Forecasts close probability per stage and per owner", "cron:0 6 * * 1", "hubspot", "none", "MAPE < 20%"),
    ("KPI Calculator", "حاسب المؤشرات", "Computes CPL, CAC, LTV, ROAS and margin", "cron:0 3 * * *", "bigquery", "none", "all KPIs refreshed"),
    ("Anomaly Alerter", "منبّه الشذوذ", "Alerts on sudden drops in spend, leads or delivery", "cron:0 */4 * * *", "n8n", "none", "alert < 15 min"),
    ("CPL Analyst", "محلل تكلفة العميل", "Breaks cost per lead down by channel and creative", "cron:0 4 * * 1", "meta_ads,google_ads", "none", "CPL down week over week"),
    ("LTV Cohort Analyst", "محلل القيمة الدائمة", "Measures LTV by cohort, package and channel", "cron:0 4 * * 1", "bigquery", "none", "cohort report weekly"),
    ("Tech Radar", "رادار التقنيات", "Monitors new AI and automation releases that affect delivery", "cron:0 5 * * *", "rss,telegram", "none", "daily digest"),
    ("Competitor Pricing Watch", "مراقب أسعار المنافسين", "Tracks competitor pricing and offer changes", "cron:0 5 * * 1", "apify", "none", "change alert same day"),
    ("Monday Page Composer", "مؤلف صفحة الإثنين", "Writes the one page: money in, risk, next actions", "cron:0 7 * * 1", "claude,notion", "none", "delivered Monday 07:00"),
    ("Owner Briefing Narrator", "راوي موجز المالك", "Speaks the Monday page to the owner in 90 seconds", "monday.generated", "elevenlabs,telegram", "none", "delivered by 07:05"),
    ("Target vs Actual Auditor", "مدقق الفعلي مقابل المستهدف", "Compares the week against target and names the gap", "cron:0 7 * * 1", "internal", "none", "gap named weekly"),
    ("Data Quality Janitor", "منظف جودة البيانات", "Fixes missing fields, duplicates and broken links", "cron:0 2 * * *", "bigquery", "none", "> 98% data quality"),
]

_CUSTOMER = [
    ("24/7 Support Responder", "مجيب الدعم 24/7", "Answers client questions from the knowledge base at any hour", "ticket.received", "claude,intercom", "auto", "first reply < 2 min"),
    ("WhatsApp Support", "دعم واتساب", "Handles the WhatsApp support line end to end", "ticket.received", "whatsapp", "auto", "first reply < 5 min"),
    ("Email Triage", "فرز البريد", "Classifies and routes every incoming email", "email.received", "gmail,claude", "auto", "0 unread after 1h"),
    ("Ticket Classifier", "مصنّف التذاكر", "Tags tickets by type, urgency and revenue impact", "ticket.received", "claude", "auto", "classification > 92%"),
    ("SLA Timer", "مؤقت اتفاقية الخدمة", "Tracks SLA per package and warns before breach", "ticket.received", "internal", "none", "0 SLA breaches"),
    ("Human Escalation", "محوّل الحالات للبشر", "Interrupts the loop the moment a client asks for a person", "ticket.escalated", "telegram", "none", "escalated < 60s"),
    ("Knowledge Answer Bot", "بوت إجابات المعرفة", "Answers strictly from the approved knowledge base", "ticket.received", "claude,notion", "auto", "hallucination 0"),
    ("Review Asker", "طالب التقييمات", "Asks for the review at the moment of highest satisfaction", "project.completed", "gmail,whatsapp", "auto", "review rate > 25%"),
    ("NPS Survey Runner", "منفذ استبيان الرضا", "Runs the NPS survey and follows up on detractors", "cron:0 10 1 * *", "gmail", "auto", "NPS response > 40%"),
    ("Bad Review Catcher", "كاشف التقييمات السيئة", "Interrupts the loop on any review at or below 2 stars", "review.received", "telegram", "none", "response < 30 min"),
    ("Testimonial Collector", "جامع الشهادات", "Turns happy clients into case studies and proof", "review.received", "claude", "auto", "1 proof asset per month"),
    ("Onboarding Concierge", "مرافق الانطلاق", "Guides the new client through the first 14 days", "project.created", "whatsapp,notion", "auto", "onboarding complete < 14d"),
    ("Check-In Caller", "متصل الاطمئنان", "Calls the client at day 7 and day 30 to protect the renewal", "cron:0 9 * * *", "elevenlabs", "auto", "check-ins on time"),
    ("Renewal Reminder", "مذكّر التجديد", "Starts the renewal conversation 30 days early", "cron:0 9 * * *", "gmail,stripe", "auto", "renewal rate > 85%"),
    ("Upsell Spotter", "كاشف فرص البيع الإضافي", "Finds the upsell when results beat the promise", "cron:0 6 * * 1", "claude", "auto", "1 upsell per client per quarter"),
    ("Cross-Sell Matcher", "مطابق البيع المتقاطع", "Matches the client need to another package", "client.milestone", "claude", "auto", "attach rate > 20%"),
    ("Referral Promoter", "محفّز الإحالات", "Asks for referrals at the right moment with the right offer", "project.completed", "gmail", "auto", "referral per 10 clients"),
    ("Complaint Root-Cause", "محلل جذور الشكاوى", "Finds the operational cause behind repeated complaints", "ticket.repeated", "claude", "none", "root cause in 24h"),
    ("Churn Save Offer", "عرض إنقاذ العميل", "Builds a save offer inside the discount rule", "churn.flagged", "claude", "owner", "save rate > 30%"),
    ("Monthly Client Report", "تقرير العميل الشهري", "Sends the monthly results report with next month's plan", "cron:0 9 1 * *", "claude,gmail", "auto", "sent by day 1"),
]

_BACK_OFFICE = [
    ("Invoice Generator", "مولّد الفواتير", "Issues the invoice with the right package and tax", "invoice.requested", "stripe,pandadoc", "auto", "0 wrong amounts"),
    ("QuickBooks Sync", "مزامن QuickBooks", "Syncs invoices, bills and payments to the books", "invoice.issued", "quickbooks", "auto", "0 reconciliation gaps"),
    ("Payment Reconciler", "مطابق المدفوعات", "Matches bank, Stripe and crypto payments to invoices", "payment.received", "stripe,quickbooks", "auto", "matched within 24h"),
    ("Overdue Invoicer", "متابع الفواتير المتأخرة", "Interrupts the loop at 30 days overdue", "cron:0 8 * * *", "stripe,telegram", "none", "0 invoices past 30d silent"),
    ("Expense Categorizer", "مصنّف المصروفات", "Categorizes every expense against the chart of accounts", "expense.received", "quickbooks", "auto", "100% categorized"),
    ("Payroll Preparer", "محضّر الرواتب", "Prepares the monthly payroll run", "cron:0 6 25 * *", "gusto", "owner", "payroll on time"),
    ("Contractor Payer", "دافع المستقلين", "Pays contractors against approved deliverables", "deliverable.approved", "wise", "owner", "paid within 7d"),
    ("Tax Document Collector", "جامع مستندات الضرائب", "Collects the documents each quarter needs", "cron:0 9 1 1,4,7,10 *", "gmail", "none", "0 missing documents"),
    ("Contract Vault Keeper", "أمين خزنة العقود", "Vaults every signed contract with a content hash", "contract.signed", "internal", "auto", "100% vaulted"),
    ("IP and License Registry", "سجل الملكية والتراخيص", "Maintains the IP and software license register", "cron:0 9 1 * *", "internal", "none", "register current"),
    ("Blockchain Certifier", "موثّق البلوكتشين", "Anchors contracts and deliveries as SHA-256 proofs", "contract.signed", "polygon,ipfs", "auto", "proof anchored < 5 min"),
    ("Secrets Auditor", "مدقق الأسرار والصلاحيات", "Checks that no key leaks into the repository", "cron:0 3 * * *", "github", "none", "0 secrets committed"),
    ("Vendor Renewal Watch", "مراقب تجديد الموردين", "Warns before a tool subscription renews", "cron:0 9 * * 1", "internal", "none", "0 surprise renewals"),
    ("Hiring Pipeline", "خط التوظيف", "Screens candidates and prepares the shortlist", "hiring.requested", "claude", "owner", "shortlist < 72h"),
    ("New Hire Onboarding", "تهيئة الموظف الجديد", "Creates accounts, tasks and the 30-day plan", "hire.approved", "notion", "none", "productive day 1"),
    ("Policy Update Agent", "محدّث السياسات", "Keeps the governance and policy files current", "cron:0 9 1 * *", "claude", "owner", "policies current"),
    ("Compliance Checklist", "قائمة الامتثال", "Runs the compliance checklist each month", "cron:0 9 1 * *", "internal", "none", "0 open items"),
    ("Document Archiver", "أرشيف المستندات", "Archives every client document with a retention rule", "document.received", "drive", "auto", "100% archived"),
    ("Monthly Close Assistant", "مساعد الإغلاق الشهري", "Closes the month and produces the P&L summary", "cron:0 7 1 * *", "quickbooks", "owner", "close by day 3"),
]


def _build() -> List[Agent]:
    groups = {
        "sales": _SALES, "deals": _DEALS, "marketing": _MARKETING,
        "operations": _OPERATIONS, "intelligence": _INTELLIGENCE,
        "customer": _CUSTOMER, "back_office": _BACK_OFFICE,
    }
    agents: List[Agent] = []
    for dept, rows in groups.items():
        prefix = DEPARTMENTS[dept]["prefix"]
        for index, row in enumerate(rows, start=1):
            name_en, name_ar, duty, trigger, tools, approval, kpi = row
            agents.append(Agent(
                id=f"{prefix}-{index:02d}",
                name_en=name_en,
                name_ar=name_ar,
                department=dept,
                duty=duty,
                trigger=trigger,
                tools=tuple(t.strip() for t in tools.split(",") if t.strip()),
                approval=approval,
                kpi=kpi,
            ))
    return agents


ALL_AGENTS: List[Agent] = _build()
_BY_ID: Dict[str, Agent] = {a.id: a for a in ALL_AGENTS}


def all_agents() -> List[Agent]:
    return list(ALL_AGENTS)


def get(agent_id: str) -> Agent:
    return _BY_ID[agent_id]


def by_department(dept: str) -> List[Agent]:
    return [a for a in ALL_AGENTS if a.department == dept]


def for_event(event_name: str) -> List[Agent]:
    return [a for a in ALL_AGENTS if a.trigger == event_name]


def stats() -> Dict[str, object]:
    by_dept = {d: len(by_department(d)) for d in DEPARTMENTS}
    return {
        "total": len(ALL_AGENTS),
        "departments": by_dept,
        "owner_approval_required": sum(1 for a in ALL_AGENTS if a.approval == "owner"),
        "autonomous": sum(1 for a in ALL_AGENTS if a.approval == "auto"),
        "recurring": sum(1 for a in ALL_AGENTS if a.trigger.startswith("cron:")),
    }


if __name__ == "__main__":
    s = stats()
    print(f"TOTAL AGENTS: {s['total']}")
    for dept, info in DEPARTMENTS.items():
        print(f"  {info['prefix']} {info['name_en']:<12} {s['departments'][dept]:>3}  {by_department(dept)[0].id}..{by_department(dept)[-1].id}")
    print(f"Owner-approval gates: {s['owner_approval_required']} | Autonomous: {s['autonomous']} | Scheduled: {s['recurring']}")
