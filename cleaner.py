def clean_data(data):
    clean = []
    seen = set()

    for item in data:
        email = item["email"]

        if email is seen:
            continue

        seen.add(email)
        clean.append(item)

    return clean