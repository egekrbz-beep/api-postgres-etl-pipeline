from transform import transform_users


def test_transform_users_cleans_fields():
    raw_users = [
        {
            "id": 1,
            "name": " Ege Kırbız  ",
            "email": " EGE@Example.COM",
            "address": {"city": " İzmir"},
            "company": {"name": " Data Co"},
            }
    ]

    result = transform_users(raw_users)

    assert len(result) == 1
    assert result[0] == {
        "id": 1,
        "full_name": "Ege Kırbız",
        "email": "ege@example.com",
        "city": "İzmir",
        "company": "Data Co",
    }


def test_transform_users_handles_missing_fields():
    raw_users = [
        {
            "id": 2,
            "name": "Ali Yılmaz",
            "email": "ali@example.com",
            "company": None,
        }
    ]

    result = transform_users(raw_users)

    assert len(result) == 1
    assert result[0] == {
        "id": 2,
        "full_name": "Ali Yılmaz",
        "email": "ali@example.com",
        "city": "",
        "company": "",
    }