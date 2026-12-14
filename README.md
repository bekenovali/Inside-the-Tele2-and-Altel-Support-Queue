# Tele2 / Altel — is the shared support queue the bottleneck?

DA Project 2, Task 2 (B2B bottleneck). Data: 8,000 public Google Play reviews of `kz.tele2.app` and `kz.altel.app` collected 2026-12-14 (7,511 clean rows in the aligned 365-day window, Dec 14, 2025 – Dec 13, 2026).

**Short answer** (see `memo.pdf`): critical 1–2★ complaints are left unanswered 1.7× more often than 3–5★ reviews (17.25% vs 10.29%, χ² = 76.71, p = 2.0e-18 → H0 rejected) and wait longer for a reply (30.1 vs 27.8 min, p = 0.044; median 23.4 vs 22.1 min, Mann–Whitney p = 0.0001 → H0 rejected). Meanwhile, support spends 3,363 replies (51.6% of all 6,521 replies) thanking 3–5★ users. Tele2 looks worse than Altel overall (14.55% vs 11.62%, p = 0.00021 → H0 rejected), but inside 1–2★ complaints both drop almost the same share (17.1% vs 17.6%). Night mean wait is higher (30.65 vs 27.90 min, p = 0.039 → H0 rejected), while medians are flat (22.8 vs 22.5 min, Mann–Whitney p = 0.49) because of rare 01:00–04:00 spikes.

| File | What it is |
|---|---|
| `data_raw.csv` | 8,000 reviews as collected (personal data inside texts masked) |
| `data_clean.csv` | Clean data, 7,511 rows × 17 columns, targets `is_replied` and `wait_minutes` |
| `analysis.ipynb` | Cleaning steps, sample check, 4 hypothesis tests, figure, exploratory & bias check |
| `data_note.pdf` | 1 page: sources, contents, cleaning, what is missing, bias check, limits |
| `memo.pdf` | 1 page: Problem → Bottleneck → H1 → H0 → Result → Advice + figure |
| `hypotheses.md` | Hypotheses fixed before testing |
| `data_dictionary.md` | Every column: meaning, type, unit, allowed range, missing code |
| `sources.md` | Google Play data sources and 4 Kazakhstan media sources with URLs |
| `collect_data.py` | Collection and PII masking script (run 2026-12-14) |
| `test_results.csv`, `cleaning_log.csv`, `support_queue.png` | Test results, cleaning log, figure |

## Reproduce
```
pip install pandas numpy scipy matplotlib nbconvert ipykernel
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```
