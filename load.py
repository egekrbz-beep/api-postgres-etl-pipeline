import logging
from database import get_connection


def load_users(users):
    if not users:
        logging.warning("Yüklenecek kullanıcı bulunamadı.")
        return

    upsert_query = """
    INSERT INTO users (id, full_name, email, city, company)
    VALUES (%s, %s, %s, %s, %s)
    ON CONFLICT (id) DO UPDATE SET
        full_name = EXCLUDED.full_name,
        email = EXCLUDED.email,
        city = EXCLUDED.city,
        company = EXCLUDED.company,
        ingested_at = CURRENT_TIMESTAMP;
    """

    rows = [
        (u["id"], u["full_name"], u["email"], u["city"], u["company"])
        for u in users
    ]

    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.executemany(upsert_query, rows)
        logging.info(f"{len(rows)} kullanıcı PostgreSQL veritabanına başarıyla yüklendi.")
    finally:
        conn.close()


if __name__ == "__main__":
    from extract import extract_users
    from transform import transform_users

    raw = extract_users()
    cleaned = transform_users(raw)
    load_users(cleaned)