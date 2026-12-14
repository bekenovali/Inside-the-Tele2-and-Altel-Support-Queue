# Data dictionary — data_clean.csv (7,511 rows, 17 columns)

| Column | Meaning | Type | Unit | Allowed range | Missing code |
|---|---|---|---|---|---|
| record_id | Hashed review identifier (SHA-256) | text (id) | – | unique (`rev_` + 12 hex) | none |
| brand | Operator brand under Mobile Telecom-Service LLP | categorical | – | `Tele2`, `Altel` | none |
| review_timestamp | Exact review time (Almaty, UTC+5) | datetime | YYYY-MM-DD HH:MM:SS | 2025-12-14 – 2026-12-13 | none |
| review_date | Calendar date of the review | date | YYYY-MM-DD | 365 unique days | none |
| year_month | Month of the review | categorical | YYYY-MM | 2025-12 – 2026-12 | none |
| review_hour | Local hour when review was posted | integer | hours | 0–23 | none |
| day_type | Weekday or weekend | categorical | – | `Weekday`, `Weekend` | none |
| time_of_day | Shift window (for H0-4) | categorical | – | `Day` (09–21), `Night` (22–08) | none |
| rating | Star rating submitted by user | integer | stars | 1–5 | none |
| is_negative | 1 if rating is 1 or 2 stars (for H0-1 & H0-2) | binary | – | 0/1 | none |
| topic | Main complaint topic from keyword rules | categorical | – | `Network`, `Tariff`, `App`, `Support`, `Other` | none |
| thumbs_up_count | Users who marked the review helpful | integer | count | 0–402 | none |
| app_version | App version reported by Google Play | categorical | – | 123 versions or `unknown` | `unknown` (889) |
| review_length | Length of review text | integer | characters | 1–501 | none |
| is_replied | **Target 1** (H0-1 & H0-3): public Google Play reply recorded | binary | – | 0/1 | none |
| reply_type | Type of public reply from keyword rules | categorical | – | `No reply`, `Thanks`, `Redirect`, `Auto-closed`, `Other` | `No reply` (990) |
| wait_minutes | **Target 2** (H0-2 & H0-4): minutes from review to public reply (**valid replied reviews only**) | float | minutes | 0.20–1,149.72 (n = 6,448) | empty (1,063: 990 unanswered + 73 edited after reply) |

*Note on `wait_minutes`:* observed only for the 6,448 reviews with a valid non-negative public reply interval; it does **not** measure waiting time for the 990 unanswered reviews (or the 73 reviews edited after the reply).

`data_raw.csv` = 8,000 rows as collected (12 columns: `record_id`, `brand`, `app_id`, `review_timestamp`, `reply_timestamp`, `rating`, `thumbs_up_count`, `app_version`, `review_created_version`, `review_text`, `reply_text`, `fetched_at_utc`), with reviewer names/avatars omitted and 9,798 phone numbers, emails, agent names, and street addresses masked before saving.
