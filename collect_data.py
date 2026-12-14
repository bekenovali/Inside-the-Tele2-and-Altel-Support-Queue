import csv, hashlib, re, datetime as dt
from google_play_scraper import Sort, reviews

APPS = [("Tele2", "kz.tele2.app", 4000), ("Altel", "kz.altel.app", 4000)]
COLS = ["record_id", "brand", "app_id", "review_timestamp", "reply_timestamp", "rating",
        "thumbs_up_count", "app_version", "review_created_version", "review_text", "reply_text", "fetched_at_utc"]

PHONE = re.compile(r"(\+?7|8)[\s\-\(\)]*\d{3}[\s\-\(\)]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")
EMAIL = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
LONG_ID = re.compile(r"\b\d{10,16}\b")
SIGN_AGENT = re.compile(r"((?:Сіздің кеңесшіңіз\s*/\s*)?Ваш консультант\s+)([А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z\-]+)", re.I)
TEXT_AGENT = re.compile(r"\b((?:консультант|оператор|менеджер|специалист)\s+)([А-ЯЁӘІҢҒҮҰҚӨҺ][а-яёәіңғүұқөһ]{2,20})\b")
ADDR = re.compile(
    r"(?:(?:мкрн?\.?\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z0-9\-]+\s*[.,\s]+)?"
    r"(?:\bул\.|\bулица)\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z\-]+(?:\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z\-]+)?(?:\s+\d+[а-яёa-z]?)?"
    r"|\b\d+\s*мкрн?\.?\s+\d+\s*(?:дом|д\.?)\b|\bмкрн?\.?\s*\d+[а-яё]?\s*,?\s*(?:дом|д\.?)\s*\d+[а-яё]?\b"
    r"|\b[а-яё]+\s+улица\s*,?\s*\d+\s*участок\b|\bжк\s+[A-Za-z][A-Za-z0-9\-]{2,20}\b"
    r"|\bмашхур\s+жусупа\s+\d+(?:\s*[а-яёa-z])?\b|\bадрес\s+аманкарагай\s+новая\b)",
    re.I,
)
SKIP = {"теле2", "tele2", "алтел", "altel", "билайн", "ватсап", "ватсапп", "казахстана", "қазақстандағы"}


def mask_text(s):
    if not isinstance(s, str):
        return s
    s = PHONE.sub("[REDACTED_PHONE]", s)
    s = EMAIL.sub("[REDACTED_EMAIL]", s)
    s = LONG_ID.sub("[REDACTED_ID]", s)
    s = SIGN_AGENT.sub(r"\1[AGENT]", s)
    s = TEXT_AGENT.sub(lambda m: m.group(0) if m.group(2).lower() in SKIP else m.group(1) + "[AGENT]", s)
    return ADDR.sub("[REDACTED_ADDRESS]", s)


def make_id(raw_id):
    return "rev_" + hashlib.sha256(("mts_kz_project2::" + str(raw_id or "")).encode()).hexdigest()[:12]


rows = []
now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
for brand, app_id, limit in APPS:
    token, count = None, 0
    while count < limit:
        res, token = reviews(app_id, lang="ru", country="kz", sort=Sort.NEWEST, count=min(200, limit - count), continuation_token=token)
        if not res:
            break
        for r in res:
            rows.append({
                "record_id": make_id(r.get("reviewId")), "brand": brand, "app_id": app_id,
                "review_timestamp": r["at"].strftime("%Y-%m-%d %H:%M:%S") if r.get("at") else None,
                "reply_timestamp": r["repliedAt"].strftime("%Y-%m-%d %H:%M:%S") if r.get("repliedAt") else None,
                "rating": r.get("score"), "thumbs_up_count": r.get("thumbsUpCount"),
                "app_version": r.get("appVersion"), "review_created_version": r.get("reviewCreatedVersion"),
                "review_text": mask_text(r.get("content")), "reply_text": mask_text(r.get("replyContent")),
                "fetched_at_utc": now,
            })
            count += 1
        if token is None:
            break

with open("data_raw.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(rows)
print("saved data_raw.csv:", len(rows))
