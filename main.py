import json
import logging
from scraper import build_primary_classes, scrape_secondary_classes
from config import OUTPUT_FILE

logging.basicConfig(level=logging.INFO)


def build_dataset():
    logging.info("Building CBSE dataset...")

    data = {
        "board": "CBSE",
        "country": "India",
        "version": "enterprise-v1",
        "classes": []
    }

    # Classes 1–8
    data["classes"].extend(build_primary_classes())

    # Classes 9–12
    data["classes"].extend(scrape_secondary_classes())

    return data


def save_json(data):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    logging.info(f"Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    dataset = build_dataset()
    save_json(dataset)