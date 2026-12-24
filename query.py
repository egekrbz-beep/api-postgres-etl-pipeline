# --- 1. ŞABLON (Genelde kopyalanır) ---
from database import get_connection


def show_users():
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            # --- 2. ASIL MANTIK (Her projede ELLE yazılır) ---
            cur.execute("SELECT id, full_name, email, city, company FROM users ORDER BY id;")
            rows = cur.fetchall()
            print(f"\nToplam {len(rows)} kayıt bulundu:\n")
            for row in rows:
                print(row)
            # -------------------------------------------------
    finally:
        conn.close()


# --- 3. ŞABLON (Genelde kopyalanır) ---
if __name__ == "__main__":
    show_users()