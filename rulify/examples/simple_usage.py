"""
Basic usage example of Rulify with hand-written rules.
"""
import os
import sys

# Allow running this file without installing the package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rulify import Rule, RuleEngine


def is_hot(ctx):
    return ctx.get("temp", 0) > 30


def turn_on_ac(ctx):
    ctx["ac"] = True
    ctx["fan_speed"] = "high"
    return ctx


def is_cold(ctx):
    return ctx.get("temp", 0) < 20


def turn_on_heater(ctx):
    ctx["heater"] = True
    ctx["target_temp"] = 23
    return ctx


def main():
    engine = RuleEngine()
    engine.add_rule(Rule("Hot", is_hot, turn_on_ac, priority=10))
    engine.add_rule(Rule("Cold", is_cold, turn_on_heater, priority=5))

    context = {"temp": 33}
    result = engine.run(context)
    print("Input:", context)
    print("Result:", result)


if __name__ == "__main__":
    main()