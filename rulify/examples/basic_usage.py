import os
import sys

# Allow running from repo root without installing the package
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from rulify.rule import Rule
from rulify.engine import RuleEngine

def is_high_temp(ctx): return ctx.get("temp") > 30
def cool_down(ctx): 
    ctx["ac"] = True
    print("Air conditioner turned ON")
    return ctx

def is_low_temp(ctx): return ctx.get("temp") < 20
def heat_up(ctx): 
    ctx["heater"] = True
    print("Heater turned ON")
    return ctx

engine = RuleEngine()
engine.add_rule(Rule("Too Hot", is_high_temp, cool_down, priority=10))
engine.add_rule(Rule("Too Cold", is_low_temp, heat_up, priority=5))

context = {"temp": 33}
result = engine.run(context)
print(result)