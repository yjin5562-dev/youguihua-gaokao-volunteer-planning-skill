# Data Policy

## Official Sources First

Use only official or province-level official sources for current-year data:

- provincial education exam authority
- provincial education department
- provincial official admissions platform
- Ministry of Education / 阳光高考
- university official admissions site for school-level admissions charters and major admission data

Third-party pages may be used only as discovery clues. Do not use them as final model data.

## Data Completeness

For current-year recommendation quality, distinguish these layers:

- P0: score-rank table / 一分一段, enrollment plan, province rules
- P1: batch control lines, admissions charter constraints, subject requirements
- P2:投档线、录取线、分专业录取 data after admissions, used for backtest and calibration

If P0 is incomplete, call the result preliminary.

## Accuracy Language

Avoid unsupported accuracy claims. Use phrases such as:

- "can be used as a planning draft"
- "rank-based screening is available"
- "final order still requires manual verification"
- "not an admission guarantee"

Do not say:

- "guaranteed admission"
- "100% accurate"
- "safe to submit without checking"

## Annual Updates

The skill is year-neutral. Update data every year. Use a data snapshot label such as:

```text
data_year: 2026
snapshot_date: 2026-06-26
```

Do not create a new skill name for each year unless the workflow itself changes.
