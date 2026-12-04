# من الفيديو إلى الكود — خريطة جملة بجملة

الفيديو: *How 137 AI Agents Run an Entire Company* — ReStructure AI (`youtube.com/shorts/z0BHjqFYwWg`).
هذه الخريطة تثبت أن كل ما ورد في الفيديو له مكان في هذا المستودع، وما لم يكن له مكان لم ندّعِه.

| # | ما يقوله الفيديو | التنفيذ في المستودع | الإثبات |
|---|---|---|---|
| 1 | 137 وكيلاً يديرون شركة كاملة | `agents/registry.py` — قائمة صريحة بـ137 وكيلاً | `tests/test_registry.py::test_total_is_137` |
| 2 | سبعة أقسام: مبيعات، صفقات، تسويق، عمليات، ذكاء، عملاء، مكتب خلفي | `DEPARTMENTS` بنفس الملف بتوزيع 22/18/22/20/16/20/19 | `test_department_distribution` |
| 3 | كل وظيفة داخل القسم لها وكيل يقوم بها | لكل وكيل `duty` و`kpi` ومحفّز خاص | `test_every_agent_is_complete` |
| 4 | لا شيء يخرج قبل موافقتك | `core/approvals.py` + 7 إجراءات محمية مسجلة في `Runtime` | `test_gate_blocks_the_proposal_until_approved` |
| 5 | كل صباح يحدد من هو جاهز للشراء | `SAL-06..10` — مسح السلوك وتقييم النية 0-100 | `test_lead_to_meeting_in_under_60_seconds` |
| 6 | يملأ أحدهم النموذج → وكيل ElevenLabs يتصل خلال 60 ثانية ويحجز الاجتماع | `SAL-01/02/11/15` + `integrations/elevenlabs.py` + `integrations/crm.book_meeting` | نفس الاختبار: `call.completed` ثم `meeting.booked` |
| 7 | غير جاهز؟ Claude يتابع حتى يصبح جاهزاً | `SAL-17/18` — تتابع 10 أيام: بريد يوم 2، واتساب يوم 5، بريد يوم 10 | `handle_cold` في `departments/sales_department.py` |
| 8 | التقويم يمتلئ ولا يبرد أي عميل | `meeting.booked` + `SAL-16` لمعالجة عدم الحضور | `handle_no_show` |
| 9 | كل صفقة مغلقة تخبر التسويق بمن يستهدف تالياً | `MKT-01/03` مشتركة في `deal.closed_won` | `test_full_deal_to_invoice_chain` |
| 10 | Claude يجد الرسالة التي يستجيب لها أفضل عملائك | `MKT-03` ثم `MKT-04` (12 خطّافاً وأفضل 3) | `handle_closed_won` |
| 11 | Higgsfield يحوّلها إلى إعلانات فيديو في دقائق | `MKT-07` + `integrations/higgsfield.py` | `publish_video_ad` |
| 12 | تحريك الميزانية نحو ما يحقق إيراداً | `MKT-21` — توزيع نسبي على الإيراد الفعلي | `compute_allocations` + `test_full_deal_to_invoice_chain` |
| 13 | عند وصول العمل، العمليات تضمن التنفيذ | `OPS-01..07` على `deal.closed_won` | `test_full_deal_to_invoice_chain` |
| 14 | عقد يُوقّع → مشروع + فريق + رسالة انطلاق للعميل | `OPS-02/03/04` | المشروع يُنشأ في `projects.db` داخل الاختبار |
| 15 | المهام والمواعيد تدير نفسها | `OPS-08` مراقب المواعيد + `OPS-09` مصعّد العوائق | معالجات `cron` و`task.blocked` |
| 16 | الفاتورة تخرج لحظة انتهاء العمل | `OPS-16` على `project.completed` ثم بوابة المالك | `invoice_status='issued'` في الاختبار |
| 17 | عقل الشركة يحتفظ بكل ما تعرفه: الأسعار، العملاء، العمليات | `brain_core.knowledge_context()` يقرأ `knowledge_base/` فعلياً | `knowledge_base/offers/pricing.md` |
| 18 | كل وكيل يعمل منه؛ مبيعات تغلق → عمليات تعرف | ناقل أحداث + نفس قواعد البيانات | `events` + `test_full_deal_to_invoice_chain` |
| 19 | كل إثنين صفحة واحدة: من أين جاء المال، ما الخطر، ما التالي | `CompanyBrain.monday_payload/markdown` | `test_monday_page_writes_a_file` |
| 20 | إيراد أكثر كل شهر | حلقة القياس: `payment.received` → `INT-02/07` → تحريك الميزانية | معالجات Intelligence + Marketing |

## ما لم ننسخه من الفيديو

| الادعاء | القرار |
|---|---|
| «10,000,000+ وكيل» في صفحة الهبوط القديمة | حُذف. الرقم الحقيقي 137، وأي رقم آخر يجب أن يأتي من السجل. |
| أسماء أدوات تجارية (Jev) | تُركت كمتغير بيئة `JEV_AI_API_KEY` دون كود وهمي يدّعي التكامل. |
| "يعمل بالكامل بدونك" | غير صحيح ولن ندّعيه: 21 إجراءً يتوقف عند موافقتك، وهذا هو التصميم. |

## كيف تتحقق بنفسك في دقيقة

```bash
python orchestrator.py demo --fresh     # السيناريو كاملاً من العميل إلى الفاتورة
pytest -q                               # 12 اختباراً
python orchestrator.py serve            # ثم افتح /dashboard
```
