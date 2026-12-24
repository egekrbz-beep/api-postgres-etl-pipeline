def transform_users(raw_users):
    cleaned_users =[]
    for user in raw_users:
        address = user.get("address") or {}
        company = user.get("company") or {}

        cleaned_user = {
            "id":user["id"],
            "full_name" : user.get("name","").strip(),
            "email" :user.get("email","").strip().lower(),
            "city": address.get("city","").strip(),
            "company": company.get("name","").strip(),
        }
        cleaned_users.append(cleaned_user)
    return cleaned_users
if __name__ == "__main__":
    from extract import extract_users

    raw = extract_users()
    transformed = transform_users(raw)
    print(f"{len(transformed)} kullanıcı dönüştürüldü.")
    print("ilk kayıt:",transformed[0])
    