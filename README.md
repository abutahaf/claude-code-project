# ai-writing-signs

مهارة (Skill) لـ Claude تفحص النصوص العربية والإنجليزية بحثاً عن علامات الكتابة بالذكاء الاصطناعي، وتحررها، وتكتب نصوصاً بلا هذه العلامات. مرجعها صفحة ويكيبيديا [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) كما كانت في 28 ديسمبر 2026.

*A Claude skill that reviews, edits and writes Arabic and English text using Wikipedia's documented signs of AI writing.*

## الاستخدام

| المهمة | مثال على الطلب |
|---|---|
| الفحص | هل هذا النص مكتوب بالذكاء الاصطناعي؟ |
| التحرير | خله طبيعي |
| الكتابة | اكتب إعلاناً بدون أسلوب الذكاء الاصطناعي |

## التثبيت في Claude Code

```bash
git clone https://github.com/abutahaf/claude-code-project
mkdir -p ~/.claude/skills
cp -R claude-code-project/ai-writing-signs ~/.claude/skills/
```

ثم ابدأ جلسة جديدة.

## سكربت الفحص

يعمل وحده دون Claude ولا يحتاج مكتبات إضافية. جُرّب على Python 3.11 و3.12 و3.13.

```bash
python3 ai-writing-signs/scripts/scan.py FILE
```

استخدم `-` بدل اسم الملف للقراءة من stdin. السكربت يطابق عبارات حرفية ويعرضها مع أرقام الأسطر، ولا يعطي حكماً ولا نسبة.

## الحدود

- غياب النتائج لا يعني أن النص بشري.
- الأسلوب وحده لا يكفي لاتهام كاتب. الدليل القاطع هو بقايا الأدوات في النص، مثل `turn0search0` و`[cite: 1]`.
- قائمة العبارات العربية اجتهاد مبني على الأنماط الإنجليزية، ولم تُختبر بدراسة.

## محتوى المستودع

| المسار | المحتوى |
|---|---|
| `ai-writing-signs/SKILL.md` | تعليمات المهارة |
| `ai-writing-signs/references/` | قائمة العلامات والمقابلات العربية |
| `ai-writing-signs/scripts/scan.py` | سكربت الفحص |
| `ai-writing-signs/evals/` | 3 حالات اختبار، لكل منها 5 معايير |
| `ai-writing-signs-workspace/` | نتائج جولة الاختبار الأولى |

في الجولة الأولى حققت المهارة 15 من 15 معياراً، مقابل 14 من 15 بدونها. شُغّلت كل حالة مرة واحدة، فالفرق لا يكفي لإثبات تحسن.

## الترخيص

الملف `ai-writing-signs/references/signs.md` ملخص مترجم من عمل محرري ويكيبيديا، ورخصته [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). لم تُحدد رخصة لبقية المستودع.
