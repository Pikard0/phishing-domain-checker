import re
import requests
from datetime import datetime

def update_blacklist(url="https://raw.githubusercontent.com/Phishing-Database/Phishing.Database/master/phishing-domains-ACTIVE.txt"):
    base_list = ["faceb00k.com", "microsoft.com", "goggle.com"]
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        fetched_domains = response.text.splitlines()[:1000]
        return list(set(base_list + fetched_domains))
    except requests.RequestException:
        return base_list

def is_phishing(url, blacklist):
    if len(url) > 75:
        return True

    suspicious_chars = ["@", "//", "-", "%", "#"]
    url_without_protocol = url.replace("https://", "").replace("http://", "")
    if any(char in url_without_protocol for char in suspicious_chars):
        return True

    if not url.startswith("https://"):
        return True

    domain_pattern = r"https?://(www\.)?([^/]+)"
    match = re.match(domain_pattern, url)
    if match:
        domain = match.group(2)
        if domain in blacklist:
            return True

    return False

def save_result(url, result):
    with open("results.txt", "a", encoding="utf-8") as file:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{time}] URL: {url} Результат: {result}\n")

def main():
    print("Аналізатор запущено!")
    blacklist = update_blacklist()

    while True:
        url = input("\nКидай посилання (або 'exit'): ")
        if url.lower() == 'exit':
            break

        if is_phishing(url, blacklist):
            result = "Підозрілий"
            print("Це фішинг!")
        else:
            result = "Безпечний"
            print("Все рівно, можна заходити.")

        save_result(url, result)
        print(f"Записав у results.txt")

if __name__ == "__main__":
    main()