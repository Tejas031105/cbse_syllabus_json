BASE_URL = "https://cbseacademic.nic.in/curriculum_2023.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CBSE-Scraper/1.0)"
}

OUTPUT_FILE = "cbse_syllabus_enterprise.json"

REQUEST_TIMEOUT = 30
RETRY_COUNT = 3
RATE_LIMIT_SECONDS = 1