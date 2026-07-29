from extractor import extract

text = extract("https://www.nbcnews.com/select/shopping/-lola-blankets-deal-of-the-day-july-2026-rcna352729")

print(text[:3000])