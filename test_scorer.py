from extractor import extract
from scorer import score_article

url = "https://www.nbcnews.com/select/shopping/-lola-blankets-deal-of-the-day-july-2026-rcna352729"

article = extract(url)

result = score_article(
    title="Lola Blankets 40% Off",
    url=url,
    text=article,
)

print(result)