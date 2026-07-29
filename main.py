from scraper import search
from sources import SEARCH_QUERIES, BRANDS, EVENT_QUERIES
from extractor import extract
from scorer import score_article
from formatter import print_deal

extra_queries = []

for brand in BRANDS:
    extra_queries.extend([
        f"{brand} sale",
        f"{brand} discount",
        f"{brand} coupon",
        f"{brand} promo code",
    ])

    for event in EVENT_QUERIES:
        extra_queries.append(f"{brand} {event}")

queries = SEARCH_QUERIES + extra_queries

best_deals = []

for query in queries:
    print(f"\n{'=' * 60}")
    print(f"Searching: {query}")

    try:
        results = search(query)

        for result in results:

            title = result.get("title", "")
            url = result.get("href", "")

            print(title)
            print(url)

            try:
                article = extract(url)

                if not article or len(article) < 250:
                    continue

                deal = score_article(
                    title=title,
                    url=url,
                    text=article,
                )

                best_deals.append(deal)

            except Exception as e:
                print("Extraction failed:", e)

            print()

    except Exception as e:
        print(e)


print("\n")
print("=" * 80)
print("TOP DEALS")
print("=" * 80)

best_deals = sorted(
    best_deals,
    key=lambda x: x["score"],
    reverse=True
)

for deal in best_deals[:20]:
    print_deal(deal)