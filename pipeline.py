from extract import extract_users
from transform import transform_users
from load import load_users


def run_pipeline():
    print("ETL pipeline başlatıldı...")
    raw_users = extract_users()
    cleaned_users = transform_users(raw_users)
    load_users(cleaned_users)
    print("ETL pipeline başarıyla tamamlandı.")


if __name__ == "__main__":
    run_pipeline()