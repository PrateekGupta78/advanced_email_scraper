from website_scraper import scrape_websites
from email_finder import find_emails
from cleaner import clean_data
from utils import save_csv

def main():
    websites = scrape_websites("data/websites.txt")
    raw_emails = find_emails(websites)
    clean_emails = clean_data(raw_emails)
    save_csv(clean_emails, "data/clean_emails.csv")

if __name__ == "__main__":
    main()