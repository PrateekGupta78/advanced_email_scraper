import requests
import re

def find_emails(websites):
    results = []

    pattern = r"[a-zA-Z0-9%_.+-]+@[a-zA-Z0-9-.]+\.[a-zA-Z]{2,}"

    for url in websites:
        try:
            response = requests.get(url, timeout=5)
            emails = re.findall(pattern, response.text)

            for email in emails:
                results.append({
                    "website": url,
                    "email": email
                })

        except:
            pass

    return results