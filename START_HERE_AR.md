# ابدأ من هنا — JO Motion Studio 1.3.0

## للمستخدم الجديد (جهاز نظيف)
1. اتأكد إن Hermes Agent متسطّب وشغّال.
2. نزّل ملف واحد بس: `01_Setup_Master_Prompt_V1.3.md`.
3. افتح محادثة جديدة مع أي موديل (DeepSeek, Claude, ChatGPT, Gemini…) وارفعله الملف واكتب: «ابدأ».
4. الموديل هيديك تعليمات تلزقها في Hermes خطوة بخطوة: فحص الجهاز ← تنزيل الحزمة والتحقق من بصمتها ← بروفايل جديد ← التثبيت ← الاختبار ← جلسة جديدة للتأكيد.

لو مصدر التنزيل لسه مش متضبط في نسختك (`source.configured = false`)، الموديل هيطلب منك تنزّل `JO-Motion-Studio-Payload-v1.3.0.zip` من الصفحة الرسمية وتديله المسار. مش هيخمّن أي رابط.

## للي عنده الحزمة الكاملة دي
- `JO-Motion-Studio-Payload-v1.3.0.zip` هو نفس الملف اللي الـ Setup بيتحقق منه (البصمة جوه البرومبت وفي `RELEASE_MANIFEST.json`).
- `documentation/` فيها دليل التثبيت، مصفوفة المنصات، طرق الحصول على الحزمة، وقائمة اختبار الجهاز النظيف.
- `validation/` فيها نتائج الاختبارات الفعلية ومستوى كل اختبار.

## لصاحب المشروع (الناشر)
بعد رفع الـ Payload على مصدر رسمي:
```bash
python3 maintainer/configure_release.py --setup 01_Setup_Master_Prompt_V1.3.md --manifest RELEASE_MANIFEST.json --github <owner/repo> --tag v1.3.0 --payload JO-Motion-Studio-Payload-v1.3.0.zip
```
(أو `--url <https-link>` أو `--gdrive <file-id>`). بعدها انشر نسخة الـ Setup المعدّلة.

## تنبيه صريح
الإجراءات مكتوبة لويندوز وماك ولينكس، لكن **ولا منصة اتجربت لسه على جهاز نظيف**. شوف `validation/REMAINING_TESTS.md`.
