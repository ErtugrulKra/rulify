"""
Performance test: process 1,000 random users with JSON rules.
Prints total duration and throughput.
"""
import os 
import sys
import random
import time

# Allow running from repo root without installing the package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from rulify.engine import RuleEngine
from rulify.json_loader import load_rules_from_json 


def random_context() -> dict:
    return {
        "temp": random.randint(10, 40),
        "stay_days": random.randint(1, 14),
        "start_day": random.choice(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]),
        "weekdays": random.randint(0, 5),
        "weekends": random.randint(0, 2),
        "children": [random.randint(1, 16) for _ in range(random.randint(0, 4))],
        "base_rate_weekday": random.choice([80, 100, 120]),
        "base_rate_weekend": random.choice([120, 150, 180]),
        "adults": random.randint(0, 8),
        "flight_price_adult": random.choice([150, 200, 250]),
        "has_flight": random.choice([True, False]),
        "has_transfer": random.choice([True, False]),
        "transfer_price": random.choice([30, 40, 50]),
        "total_package": random.randint(500, 2500),
    }


def main():
    engine = RuleEngine()
    # Use project root sample.json to keep single source of truth
    rules_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "sample.json")
    for r in load_rules_from_json(rules_path):
        engine.add_rule(r)

    n = 1000
    contexts = [random_context() for _ in range(n)]

    start = time.perf_counter()
    for ctx in contexts:
        engine.run(ctx)
    duration = time.perf_counter() - start
    throughput = n / duration if duration > 0 else float("inf")

    print(f"Processed {n} contexts in {duration:.4f}s ({throughput:.1f} ctx/s)")


if __name__ == "__main__":
    main()