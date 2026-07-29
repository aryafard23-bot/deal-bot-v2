import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def score_article(title, url, text):
    if not text:
        return None

    prompt = f"""
You are Arya's personal shopping/deal analyst.

Arya likes premium menswear, fitness, running, home upgrades, books, electronics, travel, golf, and apartment gear.
Favor real discounts, rare sales, premium brands, strong value, and clear promo codes.
Penalize generic homepages, expired sales, vague coupon pages, weak discounts, and irrelevant articles.

Return ONLY valid JSON with:
score, brand, category, discount, expires, buy_now, summary, reason, url

Title: {title}
URL: {url}

Article text:
{text[:6000]}
"""

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt,
    )

    return json.loads(response.output_text)