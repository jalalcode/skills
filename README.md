# Skills

## مسار التوأم الرقمي للشخصيات

مهارتان تعملان معاً:

| المرحلة | المهارة | المُدخل | المُخرج |
|---|---|---|---|
| 1. التحليل | [`persona-profiler-architect`](persona-profiler-architect/SKILL.md) | نصوص الشخصية (مقالات، دروس، حوارات) | Persona Dossier موثق بالشواهد + System Prompt جاهز |
| 2. التقمص | [`persona-simulation-engine`](persona-simulation-engine/SKILL.md) | الـ Persona Dossier | محاورة الشخصية بأسلوبها ومنهجها |

```
النصوص الخام ──► persona-profiler-architect ──► Dossier + System Prompt ──► persona-simulation-engine
                         ▲                                                          │
                         └──────────── تقرير الاتساق (فجوات البروفايل) ◄────────────┘
```

- الصيغة المشتركة بينهما: [`dossier-template.md`](persona-profiler-architect/references/dossier-template.md).
- `[تقرير_الاتساق]` في مهارة التقمص يُخرج فجوات البروفايل بأرقام أقسامه، لتُمرَّر إلى مهارة التحليل فترفع إصدار البروفايل.
- الـ System Prompt الناتج يعمل وحده أيضاً في Claude Projects أو Custom GPT أو Gemini Gems.

## مهارات الفيديو

| المهارة | ماذا تصنع | أدواتها |
|---|---|---|
| [`explainer-video-generator`](explainer-video-generator/SKILL.md) | فيديو شرح عمودي (شورت/ريلز): خرائط، أرقام، خط زمني، ترجمة ملوّنة | `scripts/build_short.py` |
| [`whiteboard-video-generator`](whiteboard-video-generator/SKILL.md) | فيديو سبورة: يد حقيقية بقلم ترسم رسوماً ملوّنة مفصّلة | `scripts/build_whiteboard.py` |
| [`historical-story-video-generator`](historical-story-video-generator/SKILL.md) | قصة تاريخية سينمائية عمودية: تركيب مقاطع Gemini/Veo أو صور ثابتة بمؤثرات | `scripts/assemble_story.py`، `scripts/gen_images.py` |
| [`screen-tutorial-video-generator`](screen-tutorial-video-generator/SKILL.md) | شرح موقع أو برنامج بأسلوب تسجيل الشاشة: مؤشر ونقرات وتكبير | (يسجَّل بـ Playwright ويُركَّب بـ HyperFrames) |
| [`interactive-ai-video-editor`](interactive-ai-video-editor/SKILL.md) | مخرج ومونتير برمجي تفاعلي: من الفكرة إلى فيديو كامل على 6 مراحل بالأسئلة والموافقات (Remotion أو HyperFrames أو بايثون) | `scripts/transcribe_words.py` |
| [`interactive-ai-video-editor`](interactive-ai-video-editor/SKILL.md) | مخرج ومونتير برمجي تفاعلي: 6 مراحل بالأسئلة والموافقات (استكشاف، سكريبت، صوت ومزامنة كلمة بكلمة، هوية بصرية، كود كامل، تعديلات مجمّعة) | Remotion أو HyperFrames أو Python، `scripts/transcribe_words.py` |

- كلها تُخرج الفيديو محلياً بـ [HyperFrames](https://www.npmjs.com/package/hyperframes) (`npx hyperframes check | snapshot | render`).
- تشترك في خط Readex Pro العربي داخل `explainer-video-generator/assets/fonts`، فاحفظي مجلدات الفيديو معاً.
- الإعداد في ChatGPT وGemini وQwen: [`explainer-video-generator/platforms/README.md`](explainer-video-generator/platforms/README.md).

## مهارات عامة

| المهارة | ماذا تصنع |
|---|---|
| [`phone-cleanup-guide`](phone-cleanup-guide/SKILL.md) | قائمة تنظيف للجوال (أندرويد وآيفون) مرتبة حسب الأثر: تحرير المساحة، تسريع الجهاز، إزالة الإعلانات، مع نسخ احتياطي قبل أي حذف |
