# Hypotheses (fixed before testing)

**Company:** Mobile Telecom-Service LLP (Tele2 and Altel, Kazakhstan).
**Scope & process flow:** network, tariff, or app issue → user writes a public review in Google Play → **public Google Play review-response workflow (suspected bottleneck)** → public reply (with delay) or no public reply → user moves to a private channel, remains unresolved, or churns / escalates.
**Suspected bottleneck:** handling of public Google Play reviews, specifically whether critical 1–2★ complaints receive fewer or slower public replies than 3–5★ reviews.
**Scope boundary:** public Google Play data observe only review-and-reply outcomes in this public channel. They do **not** observe Tele2/Altel's full internal support queue, other channels (call center, WhatsApp, App Store), or internal routing rules, and therefore establish **observed associations** rather than proven causal mechanisms.

**4 candidate explanations (for investigation; not proved by public review data alone):**
1. Public Google Play review handling may not prioritize 1–2★ complaints ahead of 3–5★ reviews.
2. Night shifts or high-volume days after tariff hikes may have lower response coverage in this channel.
3. One brand (Tele2 or Altel) may receive less public review-response attention than the other, or face a different mix of critical reviews.
4. Network and tariff complaints may require more effort than simple praise, leading agents to skip them or redirect them to private channels.

**Data:** public Google Play reviews of `kz.tele2.app` and `kz.altel.app`, collected 2026-12-14.
**Analysis window:** 2025-12-14 – 2026-12-13 (365 days, both brands covered equally; 7,511 reviews).
**Unit of analysis:** one review. **Nominal α = 0.05**, all tests two-sided. Because 4 hypothesis tests are run simultaneously, a Bonferroni-adjusted threshold is **α / 4 = 0.0125** (reported alongside nominal results so borderline p-values near 0.04 are interpreted cautiously).
**Targets:** `is_replied` (0 = no public reply, 1 = replied; n = 7,511) and `wait_minutes` (minutes from review to public reply, observed **only for replied reviews with valid non-negative reply times**, n = 6,448; excludes 990 unanswered reviews and 73 edited-after-reply records).

| # | H1 (what we expect) | H0 (what we test) | Test |
|---|---|---|---|
| H0-1 | 1–2★ complaints are left unanswered in Google Play at a different rate than 3–5★ reviews | Share of unanswered public reviews is the same for 1–2★ and 3–5★ reviews (all 7,511 reviews) | χ² 2×2 |
| H0-2 | Among replied reviews, 1–2★ complaints wait a different average time than 3–5★ reviews | Mean reply wait time (minutes) is the same for 1–2★ and 3–5★ reviews (**replied reviews with valid reply time only**, n = 6,448; excludes unanswered reviews) | Welch t-test (+ Mann–Whitney rank check) |
| H0-3 | Tele2 and Altel have different shares of unanswered Google Play reviews | Share of unanswered public reviews is the same for Tele2 and Altel (all 7,511 reviews) | χ² 2×2 |
| H0-4 | Among replied reviews, reviews posted at night (22:00–08:59) wait a different average time than daytime (09:00–21:59) | Mean reply wait time (minutes) is the same in night and daytime hours (**replied reviews with valid reply time only**, n = 6,448; excludes unanswered reviews) | Welch t-test (+ Mann–Whitney rank check) |

Wording: we report "H0 rejected" or "H0 not rejected", never "proved", and frame significant findings as observed associations in Google Play replies rather than causal proof. Anything outside these 4 pairs is labelled exploratory.
