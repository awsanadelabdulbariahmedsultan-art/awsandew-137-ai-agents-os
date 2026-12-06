-- 1. جدول العملاء المحتملين (من الموقع و Google Forms و n8n)
CREATE TABLE IF NOT EXISTS public.leads (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    name TEXT,
    email TEXT,
    phone TEXT,
    service TEXT,
    source TEXT DEFAULT 'website',
    notes TEXT,
    status TEXT DEFAULT 'new'
);

-- 2. جدول المدفوعات والتحويلات (EVM / PayPal / Floosak / محلي)
CREATE TABLE IF NOT EXISTS public.payments (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    gateway TEXT NOT NULL,
    tx_reference TEXT UNIQUE NOT NULL,
    amount_usd NUMERIC(12, 2),
    currency TEXT DEFAULT 'USD',
    payer_contact TEXT,
    plan_name TEXT,
    status TEXT DEFAULT 'pending',
    raw_payload JSONB
);

-- 3. جدول سجل تنفيذ الوكلاء (137 AI Agents)
CREATE TABLE IF NOT EXISTS public.agent_logs (
    id BIGSERIAL PRIMARY KEY,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    agent_code TEXT NOT NULL,
    task_type TEXT,
    status TEXT DEFAULT 'completed',
    summary TEXT
);

-- تفعيل الحماية (RLS) فوراً على جميع الجداول لمنع الوصول العام
ALTER TABLE public.leads ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.payments ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.agent_logs ENABLE ROW LEVEL SECURITY;
