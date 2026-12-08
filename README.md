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
