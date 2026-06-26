---
name: youguihua-gaokao-volunteer-planning
description: Use when helping with Chinese Gaokao volunteer application planning, 高考志愿填报, 高报, 优规划高报模型, 冲稳保, 一分一段, 位次, 招生计划, 院校专业组, 专业+院校, 选科要求, 批次规则, 志愿方案生成, or checking whether a Gaokao plan is reasonable using current official data. This skill supports annually updated data such as 2026, 2027, and later; the year is a data version, not a separate skill.
---

# Youguihua Gaokao Volunteer Planning

Use this skill to generate, review, or explain Chinese 高考志愿填报 plans with the 优规划高报模型 workflow.

## Core Rule

Do not promise admission. Treat every output as a decision-support draft that must be checked against the current provincial exam authority, the school admissions plan, and the university admissions charter.

## Required Inputs

Ask for missing critical fields before making a recommendation:

- province
- year, default to the current Gaokao year if the user is asking about current admissions
- track or subject combination, such as 物理类、历史类、物化生、政史地、综合
- score and/or rank; if rank is available, use rank as the primary anchor
- batch, such as 本科批、本科提前批、专科批
- preferences: major, city, school level, public/private, tuition, risk tolerance

If the user provides both score and rank, prioritize rank.

## Workflow

1. Identify the province rule model:
   - 院校专业组
   - 专业+院校
   - 院校志愿
   - dynamic ranking or other provincial special rules
2. Check data readiness:
   - current-year score-rank table / 一分一段
   - current-year enrollment plan / 招生计划
   - batch control lines
   - school group, major code, subject requirements
3. Generate or review candidate results:
   - 冲刺: plausible but higher risk
   - 稳妥: closer to the candidate rank and plan constraints
   - 保底: lower risk, must be real protection
4. Review constraints:
   - subject requirements
   - medical, language, single-subject, gender, political review, or interview conditions
   - public/private, tuition, campus, cooperative programs
5. Output a plan with caveats and a final verification checklist.

## Using The Model

If an API endpoint is configured, call the helper script:

```bash
python scripts/query_youguihua_model.py --province 安徽 --track 物理类 --subjects 物化生 --score 524 --rank 104127 --batch 本科批
```

The script reads:

- `YOUGUIHUA_API_URL`
- `YOUGUIHUA_API_KEY` if the endpoint requires authentication

If no endpoint is configured, provide a structured planning review instead of inventing model results.

## Data Versioning

Do not name the skill after a year. Use a stable skill name and cite data versions in the answer:

- Skill version: the workflow package version
- Data year: 2026, 2027, etc.
- Data snapshot date: the date official sources were last checked

For current-year work, say whether key data is complete. A plan based on current enrollment plans but missing current score-rank data should be marked as preliminary.

## Output Shape

For a planning answer, include:

- input summary
- data readiness
- recommended plan or review result
- high-risk items
- final manual checks

For a generated recommendation table, include:

- band: 冲刺、稳妥、保底
- school
- group or major unit
- major
- plan count if available
- recent rank or model rank basis
- risk note
- verification note

See `references/OUTPUT_SCHEMA.md` for a compact JSON shape.

## References

- Read `references/DATA_POLICY.md` when the task concerns official sources, current-year data freshness, or whether a result can be used for final submission.
- Read `references/OUTPUT_SCHEMA.md` when an integration asks for machine-readable output.
