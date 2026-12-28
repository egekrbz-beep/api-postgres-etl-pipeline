import logging
import os
import psycopg2
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri yükler
load_dotenv()


def get_connection():
    """PostgreSQL veritabanına bağlantı açar ve bağlantı nesnesini döndürür."""
    return psycopg2.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=os.getenv("POSTGRES_PORT", "5432"),
    )


def create_tables():
    """ETL verilerinin yazılacağı tabloyu (yoksa) oluşturur."""
    create_query = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        full_name VARCHAR(150) NOT NULL,
        email VARCHAR(150) UNIQUE NOT NULL,
        city VARCHAR(100),
        company VARCHAR(150),
        ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    conn = get_connection()
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(create_query)
        logging.info("PostgreSQL bağlantısı başarılı ve 'users' tablosu hazır.")
    finally:
        conn.close()


if __name__ == "__main__":
    create_tables()