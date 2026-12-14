# Hypotheses (fixed before testing)

**Company:** Mobile Telecom-Service LLP (Tele2 and Altel, Kazakhstan).
**Process flow:** network or tariff problem → user writes a review in Google Play → **shared Tele2/Altel support queue (bottleneck)** → agent replies or skips it → problem solved or user leaves / complains to regulator.
**Suspected bottleneck:** the shared digital support queue does not put urgent 1–2★ complaints ahead of 3–5★ reviews.

**4 possible reasons:**
1. Support does not sort 1–2★ complaints ahead of 3–5★ praise.
2. Night shifts or busy days after tariff hikes do not have enough agents.
3. One brand (Tele2 or Altel) gets less support attention than the other.
4. Network and tariff complaints take more effort than simple reviews, so agents skip or redirect them.

**Data:** public Google Play reviews of `kz.tele2.app` and `kz.altel.app`, collected 2026-12-14.
**Analysis window:** 2025-12-14 – 2026-12-13 (365 days, both brands covered equally; 7,511 reviews).
**Unit of analysis:** one review. **α = 0.05**, all tests two-sided.
**Targets:** `is_replied` (0 = unanswered, 1 = replied) and `wait_minutes` (minutes from review to support reply).

| # | H1 (what we expect) | H0 (what we test) | Test |
|---|---|---|---|
| H0-1 | 1–2★ complaints are left unanswered at a different rate than 3–5★ reviews | Share of unanswered reviews is the same for 1–2★ and 3–5★ reviews | χ² 2×2 |
| H0-2 | 1–2★ complaints wait a different average time than 3–5★ reviews | Average wait time (minutes) is the same for 1–2★ and 3–5★ reviews (replied reviews only) | Welch t-test (+ Mann–Whitney check) |
| H0-3 | Tele2 and Altel have different shares of unanswered reviews | Share of unanswered reviews is the same for Tele2 and Altel | χ² 2×2 |
| H0-4 | Reviews posted at night (22:00–08:59) wait a different average time than daytime (09:00–21:59) | Average wait time (minutes) is the same in night and daytime hours | Welch t-test (+ Mann–Whitney check) |

Wording: we report "H0 rejected" or "H0 not rejected", never "proved". Anything outside these 4 pairs is labelled exploratory.
