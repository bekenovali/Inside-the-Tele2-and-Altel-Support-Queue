# Tele2 / Altel — public Google Play review responses as a bottleneck

DA Project 2, Task 2 (B2B bottleneck). Data: 8,000 public Google Play reviews of `kz.tele2.app` and `kz.altel.app` collected 2026-12-14 (7,511 clean rows in the aligned 365-day window, Dec 14, 2025 – Dec 13, 2026).

**Scope & short answer** (see `memo.pdf`): this analysis examines **observed associations in public Google Play review replies** — it does **not** observe Tele2/Altel's full internal support queue or prove why individual reviews go unanswered.
- **Strong differences in unanswered share** (all 7,511 reviews; both survive Bonferroni α = 0.0125 across 4 tests): 1–2★ reviews are left unanswered 1.7× more often than 3–5★ reviews (17.25% vs 10.29%, χ² = 76.71, p = 2.0e-18 → H0-1 rejected). Overall, Tele2 has a higher unanswered share than Altel (14.55% vs 11.62%, χ² = 13.77, p = 0.00021 → H0-3 rejected), though an exploratory split shows nearly identical no-reply rates inside 1–2★ reviews (17.1% vs 17.6%) because Tele2 has a larger share of 1–2★ reviews (53.6% vs 27.8%).
- **Weak / borderline differences in reply wait time** (**replied reviews with valid timestamps only, n = 6,448**; excludes 990 unanswered reviews and 73 edited-after-reply records, so these tests do **not** describe wait times for users who received no reply): 1–2★ mean wait is 30.13 vs 27.76 min (Welch t = 2.02, p = 0.044; median 23.4 vs 22.1 min, Mann–Whitney rank check p = 0.0001), and night mean wait is 30.65 vs 27.90 min (Welch t = 2.06, p = 0.039; medians flat at 22.8 vs 22.5 min, Mann–Whitney p = 0.49 due to rare 01:00–04:00 spikes). Both Welch tests reject H0 only at nominal unadjusted α = 0.05 and do **not** meet Bonferroni α = 0.0125 across 4 tests, so they should be interpreted cautiously.
- **Exploratory channel breakdown:** 3,363 agent-signed thank-you replies go to 3–5★ reviews (51.6% of all 6,521 public replies), 1,809 of 1–2★ reviews (58.0% of all 1–2★) are redirected to WhatsApp/email, and 127 replies (60 on 1–2★) are bot auto-close errors.

| File | What it is |
|---|---|
| `data_raw.csv` | 8,000 reviews as collected (personal data inside texts masked) |
| `data_clean.csv` | Clean data, 7,511 rows × 17 columns, targets `is_replied` and `wait_minutes` (replied only) |
| `analysis.ipynb` | Cleaning steps, sample check, 4 hypothesis tests, figure, exploratory & bias/scope check |
| `data_note.pdf` | 1 page: sources, contents, cleaning, what is missing, bias & scope check, limits |
| `memo.pdf` | 1 page: Problem → Bottleneck → H1 → H0 → Result → Advice + figure |
| `hypotheses.md` | Hypotheses fixed before testing (including scope, replied-only & multiple-testing notes) |
| `data_dictionary.md` | Every column: meaning, type, unit, allowed range, missing code |
| `sources.md` | Google Play data sources and 4 Kazakhstan media sources with URLs |
| `collect_data.py` | Collection and PII masking script (run 2026-12-14) |
| `test_results.csv`, `cleaning_log.csv`, `support_queue.png` | Test results (with interpretation notes), cleaning log, figure |

## Reproduce
```
pip install pandas numpy scipy matplotlib nbconvert ipykernel
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```
