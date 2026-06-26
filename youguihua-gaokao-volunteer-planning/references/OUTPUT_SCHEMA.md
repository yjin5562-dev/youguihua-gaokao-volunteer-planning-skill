# Output Schema

Use this shape when an integration needs machine-readable results.

```json
{
  "input": {
    "province": "安徽",
    "year": 2026,
    "track": "物理类",
    "subjects": "物化生",
    "score": 524,
    "rank": 104127,
    "batch": "本科批"
  },
  "data_readiness": {
    "score_rank": "complete|missing|partial",
    "enrollment_plan": "complete|missing|partial",
    "rules": "complete|missing|partial",
    "snapshot_date": "2026-06-26"
  },
  "recommendations": [
    {
      "band": "冲刺",
      "school": "示例大学",
      "unit": "院校专业组或专业+院校",
      "major": "示例专业",
      "plan_count": 10,
      "rank_basis": "近年位次或模型依据",
      "risk_note": "风险说明",
      "verification_note": "需复核项"
    }
  ],
  "warnings": [
    "This is not an admission guarantee."
  ],
  "manual_checks": [
    "Check provincial exam authority documents.",
    "Check university admissions charter.",
    "Check subject and physical requirements."
  ]
}
```
