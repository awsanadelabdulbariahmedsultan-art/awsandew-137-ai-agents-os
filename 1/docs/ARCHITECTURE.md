# بنية النظام — AWSAN DEW 137 AI Agents OS

> **المالك:** ENG.AWSAN ADEL ABDULBARI AHMED SULTAN · **الجهة:** مؤسسة أوسان دو لخدمات التسويق (اليمن)
> هذا الملف يشرح كيف يعمل النظام فعلياً في الكود، لا كيف يُفترض أن يعمل.

---

## 1. المبدأ الحاكم

كل رقم أو وعد في المستودع يجب أن يقابله كود قابل للتشغيل والاختبار:

| الوعد | الدليل في الكود |
|---|---|
| 137 وكيلاً | `agents/registry.py` → `len(ALL_AGENTS) == 137` |
| 7 أقسام | `DEPARTMENTS` بنفس الملف |
| لا يخرج شيء بدون موافقة | `core/approvals.py` — لا يوجد مسار تنفيذ آخر |
| عقل واحد للشركة | `brain_core.py` + `databases/` المشتركة |
| تقرير إثنين من أرقام حقيقية | `CompanyBrain.monday_payload()` |

## 2. المكوّنات

```text
                    ┌──────────────────────────────────────────┐
                    │        Company Brain (brain_core.py)     │
                    │  knowledge_base/ + customers/projects/    │
                    │  money/company.db + approval gate         │
                    └───────────────▲──────────────────────────┘
                                    │ يقرأ ويكتب كل وكيل
  webhook / cron / dashboard        │
            │                       │
            ▼                       │
   ┌────────────────┐      ┌────────┴─────────┐      ┌──────────────────┐
   │  Event Bus     │─────▶│ 7 Departments    │─────▶│ Approval Gate    │
   │ core/events.py │      │ 137 agents       │      │ core/approvals.py│
   └────────────────┘      └────────┬─────────┘      └────────┬─────────┘
            ▲                       │                         │
            │                       ▼                         ▼
   ┌────────────────┐      ┌──────────────────┐      ┌──────────────────┐
   │ API + dashboard│      │ integrations/    │      │ Telegram / Slack │
   │ main.py        │      │ Claude/Eleven/.. │      │ إشعار المالك     │
   └────────────────┘      └──────────────────┘      └──────────────────┘
```

| الطبقة | الملف | المسؤولية |
|---|---|---|
| السجل | `agents/registry.py` | 137 وكيلاً: المعرّف، الاسم، الواجب، المحفّز، الأدوات، بوابة الاعتماد، مؤشر الأداء |
| الناقل | `core/events.py` | نشر/اشتراك + تخزين كل حدث في `events` |
| البوابة | `core/approvals.py` | طلب → انتظار → موافقة/رفض → تنفيذ مرة واحدة |
| العقل | `brain_core.py` | معرفة المؤسسة، حساب صفحة الإثنين، التنبيهات |
| الأقسام | `departments/*.py` | منطق العمل الفعلي لكل قسم |
| التكاملات | `integrations/*.py` | استدعاءات خارجية آمنة مع وضع DRY_RUN |
| التشغيل | `core/runtime.py` | تجميع كل ما سبق في كائن واحد |
| الواجهة | `main.py` + `dashboard/` | API ولوحة تحكم حيّة |

## 3. قاعدة التصميم: الأقسام لا تتكلم مع بعضها

قسم المبيعات لا يستدعي قسم العمليات مباشرة. هو ينشر حدثاً:

```python
return [("deal.closed_won", payload, "DEA-17")]
```

وكل من يهمه الحدث يشترك فيه. هذا ما يجعل جملة «عندما يغلق قسم المبيعات صفقة، قسم العمليات يعرف» صحيحة تقنياً، ويمنع الشبكة المتشابكة من الاستدعاءات.

## 4. كتالوج الأحداث

| الحدث | المصدر | يستهلكه |
|---|---|---|
| `lead.captured` | الموقع / الإعلانات / واتساب | Sales (SAL-01…) |
| `lead.scored` | SAL-09 | SAL-10 |
| `lead.hot` | SAL-10 | SAL-11 المتصل |
| `call.completed` | SAL-11 | SAL-12, SAL-15 |
| `meeting.booked` | SAL-15 | Sales + Deals (DEA-02/03/04) |
| `deal.opened` | DEA-01 | DEA-07 (طلب عرض ← بوابة) |
| `proposal.sent` | DEA-07 بعد الموافقة | DEA-09 (عقد ← بوابة) |
| `contract.signed` | PandaDoc | Deals, Operations, Back Office |
| `deal.closed_won` | DEA-17 | Marketing, Operations, Intelligence, Customer |
| `creative.published` | MKT-07 بعد الموافقة | MKT-09/10/11 |
| `campaign.live` | MKT-11 | MKT-20 + Budget Mover |
| `project.created` | OPS-02 | OPS-03..07, CST-12 |
| `project.completed` | OPS-14 | OPS-16 (فاتورة ← بوابة), CST-08 |
| `invoice.issued` | OPS-16 بعد الموافقة | INT-03, BKO-01/02 |
| `payment.received` | Stripe | INT-02/07, MKT-20, BKO-03 |
| `review.received` | العميل | CST-10/11 |
| `monday.run` | الجدولة | INT-13/14 |

## 5. بوابة الموافقة

الإجراء المحمي لا يُنفّذ إلا عبر دالة مسجّلة في `Runtime._register_actions`:

```python
gate.request("Deals (18 Agents)", "DEA-07", "deals.send_proposal", summary, payload)
# → صف في جدول approvals بحالة pending + إشعار تيليجرام
gate.approve(approval_id)   # تنفيذ واحد فقط + تسجيل النتيجة
gate.reject(approval_id)    # لا تنفيذ إطلاقاً
```

الإجراءات المحمية حالياً:

| المفتاح | متى | الوكيل |
|---|---|---|
| `deals.send_proposal` | إرسال عرض سعر | DEA-07 |
| `deals.send_contract` | إرسال عقد | DEA-09 |
| `marketing.publish_video_ad` | إنتاج/نشر إعلان فيديو | MKT-07 |
| `marketing.launch_campaign` | إطلاق حملة مدفوعة | MKT-11 |
| `marketing.move_budget` | تحريك ميزانية | MKT-21 |
| `operations.issue_invoice` | إصدار فاتورة | OPS-16 |
| `customer.save_offer` | عرض إنقاذ عميل | CST-19 |

**استثناء مقصود:** الاتصال برد على عميل ملأ النموذج بنفسه يتم تلقائياً خلال 60 ثانية، لأن النموذج موافقة صريحة على التواصل. كل ما هو خارجي أو مالي يبقى خلف البوابة.

## 6. نموذج البيانات

| الملف | الجدول | المحتوى |
|---|---|---|
| `databases/company.db` | `events` | كل حدث: الاسم، الحمولة، المصدر، الوقت |
| | `approvals` | الطلبات وقراراتها ونتائجها |
| | `agent_runs` | سجل تنفيذ كل وكيل |
| `databases/customers.db` | `leads` | العملاء المحتملون ودرجة نيتهم |
| `databases/projects.db` | `projects` | المشاريع، الموعد، التقدم، المصدر |
| `databases/money.db` | `transactions` | الإيراد، المصدر الإعلاني، حالة الفاتورة |

كل الملفات مستثناة من git عبر `.gitignore`.

## 7. صفحة الإثنين

`CompanyBrain.monday_payload()` يحسب من قاعدة البيانات:

1. **من أين جاء المال:** مجموع `transactions` هذا الأسبوع مجمّعاً حسب `ad_source` (الفواتير الصادرة والمدفوعة فقط).
2. **ما المعرض للخطر:** مشاريع متأخرة + قرارات معلّقة + أسبوع بلا إيراد.
3. **ما الخطوة التالية:** أعلى 3 قرارات معلّقة، وإلا مراجعة أعلى 3 عملاء خطراً.

النتيجة تُحفظ في `reports/monday-YYYY-MM-DD.md` وتُرسل إلى تيليجرام.

## 8. إضافة وكيل جديد

1. أضف صفاً في القسم المناسب داخل `agents/registry.py`.
2. أضف معالجة الحدث في `departments/<القسم>.py`.
3. إن كان الإجراء خارجياً أو مالياً: سجّله في `gate.register` واستدعِ `gate.request`.
4. أضف اختباراً في `tests/`. عدد الوكلاء سيتغير، فحدّث `tests/test_registry.py` والـREADME معاً.

## 9. السلوك عند الفشل

- فشل وكيل واحد لا يوقف الشركة: `EventBus._dispatch` يعزل الاستثناء ويسجله.
- غياب أي مفتاح API لا يوقف التشغيل: كل تكامل يعود لوضع `dry-run` ويقول ذلك صراحة في سجل الوكيل.
- حارس عمق الأحداث يمنع الحلقات اللانهائية.
- لا يوجد أي مسار يسمح بتنفيذ إجراء محمي بدون صف موافقة.
