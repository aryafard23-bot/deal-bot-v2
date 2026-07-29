from rich.console import Console
from rich.panel import Panel

console = Console()

def print_deal(deal):
    score = deal.get("score", "?")
    brand = deal.get("brand", "Unknown")
    category = deal.get("category", "")
    discount = deal.get("discount", "")
    expires = deal.get("expires", "")
    summary = deal.get("summary", "")
    reason = deal.get("reason", "")
    url = deal.get("buy_now") or deal.get("url", "")

    text = f"""
💰 {discount}

📦 {category}

⏰ Ends: {expires}

Summary:
{summary}

Why you'll care:
{reason}

🔗 {url}
"""

    console.print(
        Panel(
            text,
            title=f"⭐ {score}/100 • {brand}",
            expand=False,
        )
    )