# Advanced Email Scraper (Python)

A Python-based project that scrapes real email addresses from websites
using HTTP requests and regular expressions, cleans duplicate data, and
exports the results into a CSV file.

This project is designed for learning, practice, and portfolio showcase
purposes.

---

## 🚀 Features

- Reads a list of websites from a text file
- Opens real websites using HTTP requests
- Extracts email addresses using regex
- Removes duplicate emails
- Exports clean data into a CSV file
- Simple, beginner-friendly code structure

---

## 🗂️ Project Structure

advanced_email_scraper/│ ├── main.py                # Main entry point ├── website_scraper.py     # Reads websites from file ├── email_finder.py        # Scrapes emails from websites ├── cleaner.py             # Removes duplicate emails ├── utils.py               # Saves data into CSV │ ├── data/ │   ├── websites.txt       # Input websites list │   └── clean_emails.csv   # Output CSV (generated) │ ├── requirements.txt ├── .gitignore └── README.md


---

## 🧠 How the Project Works

1. websites.txt contains a list of website URLs  
2. website_scraper.py reads all websites into a list  
3. email_finder.py visits each website and extracts emails  
4. cleaner.py removes duplicate email entries  
5. utils.py saves the final clean data into a CSV file  
6. main.py controls the complete workflow  

---

## ⚙️ Installation

### 1️⃣ Clone the repository
`bash
git clone https://github.com/USERNAME/advanced-email-scraper.git
cd advanced-email-scraper

2️⃣ Install dependencies
Bash
pip install -r requirements.txt


▶️ How to Run
Add website URLs in:

data/websites.txt

Example:
https://example.com
https://httpbin.org


Run the project:
Bash
python main.py


📄 Output
After successful execution, a CSV file will be created at:
data/clean_emails.csv


Sample Output:
website,email
https://httpbin.org,me@kennethreitz.org


⚠️ Important Notes

Not all websites contain visible email addresses.

Some websites use JavaScript, which this scraper does not handle.

Empty CSV output does NOT mean the code is wrong.

This project is intended for educational and ethical use only.



🛠️ Tech Stack
Python
requests
Regular Expressions (regex)
CSV file handling

🔮 Future Improvements

Contact/About page crawling

Email validation

User-Agent & headers handling

Rate limiting and retry logic

Proxy support


👤 Author
Prateek Gupta
Aspiring Python Developer | Lead Generation & Automation


📜 Disclaimer
This project is for learning and demonstration purposes only. Always respect website terms of service and legal guidelines while scraping data.