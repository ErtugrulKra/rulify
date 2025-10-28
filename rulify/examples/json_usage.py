"""
Example of using the JSON loader with rules.json.
"""
import os
import sys

# Allow running from repo root without installing the package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from rulify import RuleEngine, load_rules_from_json

def main():
    engine = RuleEngine()
    rules_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "sample.json")
    for r in load_rules_from_json(rules_path):
        engine.add_rule(r)

    context = {
        "temp": 33,
        "stay_days": 8,
        "start_day": "Monday",
        "weekdays": 3,
        "weekends": 2,
        "base_rate_weekday": 100,
        "base_rate_weekend": 150,
        "children": [3, 8, 14],
        "adults": 5,
        "flight_price_adult": 200,
        "has_flight": True,
        "has_transfer": True,
        "transfer_price": 50,
        "total_package": 1000,
    }

    result = engine.run(context)
    print("Input:", context)
    print("Result:", result)


if __name__ == "__main__":
    main()