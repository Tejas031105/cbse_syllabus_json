from bs4 import BeautifulSoup
from typing import List, Dict
import requests

from utils import fetch_html, clean_text
from config import BASE_URL


# =====================================================
# CLASSES 1–8 (NCERT STRUCTURE)
# =====================================================
def build_primary_classes() -> List[Dict]:
    primary_subjects = {
        "Class 1": ["English", "Hindi", "Mathematics", "EVS"],
        "Class 2": ["English", "Hindi", "Mathematics", "EVS"],
        "Class 3": ["English", "Hindi", "Mathematics", "EVS"],
        "Class 4": ["English", "Hindi", "Mathematics", "EVS"],
        "Class 5": ["English", "Hindi", "Mathematics", "EVS"],
        "Class 6": ["English", "Hindi", "Mathematics", "Science", "Social Science", "Sanskrit"],
        "Class 7": ["English", "Hindi", "Mathematics", "Science", "Social Science", "Sanskrit"],
        "Class 8": ["English", "Hindi", "Mathematics", "Science", "Social Science", "Sanskrit"],
    }

    results = []

    for cls, subjects in primary_subjects.items():
        results.append({
            "class": cls,
            "source": "NCERT",
            "subjects": [{"name": sub} for sub in subjects]
        })

    return results


# =====================================================
# CLASSES 9–12 SCRAPER
# =====================================================
def scrape_secondary_classes() -> List[Dict]:
    html = fetch_html(BASE_URL)
    soup = BeautifulSoup(html, "lxml")

    classes_data: List[Dict] = []
    sections = soup.find_all(["h2", "h3", "h4"])

    current_group = None

    for tag in sections:
        text = clean_text(tag.get_text()).lower()

        if "secondary curriculum" in text:
            current_group = "Class 9-10"
            classes_data.append({
                "class_group": current_group,
                "source": "CBSE",
                "subjects": []
            })

        elif "senior secondary" in text:
            current_group = "Class 11-12"
            classes_data.append({
                "class_group": current_group,
                "source": "CBSE",
                "subjects": []
            })

        ul = tag.find_next("ul")

        if ul and current_group:
            links = ul.find_all("a")

            for a in links:
                name = clean_text(a.get_text())
                href = a.get("href")

                if name and href:
                    full_link = requests.compat.urljoin(BASE_URL, href)

                    classes_data[-1]["subjects"].append({
                        "name": name,
                        "url": full_link
                    })

    return classes_data