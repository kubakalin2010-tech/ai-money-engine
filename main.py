from datetime import datetime
import json
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

LOG_FILE = DATA_DIR / "activity.json"


def log_event(event, details=None):
    entry = {
        "time": datetime.now().isoformat(),
        "event": event,
        "details": details or {}
    }

    history = []

    if LOG_FILE.exists():
        history = json.loads(LOG_FILE.read_text())

    history.append(entry)
    LOG_FILE.write_text(json.dumps(history, indent=2))

    print(f"[AI MONEY ENGINE] {event}")


def main():
    print("AI MONEY ENGINE 0.1")
    print("System uruchomiony.")
    log_event("system_started", {"version": "0.1"})
    print("Brak prawdziwych transakcji. Tryb testowy.")


if __name__ == "__main__":
    main()
