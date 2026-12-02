import json
from pathlib import Path
from datetime import datetime

DATA = Path("data")
DATA.mkdir(exist_ok=True)

def save_result(product, interest, revenue=0, costs=0):
    file = DATA / "results.json"
    results = json.loads(file.read_text()) if file.exists() else []

    results.append({
        "date": datetime.now().isoformat(),
        "product": product,
        "interest": interest,
        "revenue": revenue,
        "costs": costs,
        "profit": revenue - costs
    })

    file.write_text(json.dumps(results, indent=2))
    print("Wynik zapisany.")

if __name__ == "__main__":
    save_result("test_product", 0)
