# Python 3.10+ (built-in generics) + Callable/Annotated
# Allowed imports for typing:
#   from collections.abc import Callable
#   from typing import Annotated
# No List/Dict/Tuple/Optional.

def make_multiplier(factor: int) -> callable:
    """Return a function that multiplies its integer input by `factor`."""
    def mul(x):
        return x * factor
    return mul

def apply_if(value: str, predicate: str, transform: str) ->bool | str | None:
    """
    If `predicate(value)` is True, return `transform(value)`, else return value.
    """
    if predicate(value):
        return transform(value)
    return value

def pipeline(items, steps):
    """
    Apply a sequence of functions to a list of items.
    Each step takes and returns a list of items.
    """
    data = items
    for step in steps:
        data = step(data)
    return data

def safe_execute(fn, *args, **kwargs):
    """
    Execute fn(*args, **kwargs).
    Return a tuple of (result_or_none, error_or_none).
    """
    try:
        return fn(*args, **kwargs), None
    except Exception as e:
        return None, e

def parse_config(raw_lines):
    """
    Parse 'KEY=VALUE' lines into a dict.
    Ignore malformed lines.
    """
    result = {}
    for line in raw_lines:
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        result[key.strip()] = value.strip()
    return result

def bounded_average(nums, lower_bound, upper_bound):
    """
    Average numbers but assert that bounds are sensible (using Annotated).
    If nums is empty, return None.
    """
    if not nums:
        return None
    avg = sum(nums) / len(nums)
    if avg < lower_bound:
        return lower_bound
    if avg > upper_bound:
        return upper_bound
    return avg

class Repository:
    """
    Minimal in-memory repo with pluggable loader/validator hooks.
    """
    def __init__(self, loader, validator):
        # loader: given a key, returns a record dict
        # validator: given a record dict, returns True/False
        self._loader = loader
        self._validator = validator
        self._cache = {}

    def get(self, key):
        if key in self._cache:
            return self._cache[key]
        record = self._loader(key)
        if not self._validator(record):
            raise ValueError("Invalid record")
        self._cache[key] = record
        return record

# --- Example usage (keep working after you add hints) ---

double = make_multiplier(2)
print(double(7))

print(apply_if(10, lambda v: v % 2 == 0, lambda v: v // 2))

steps = [
    lambda xs: [x for x in xs if x >= 0],
    lambda xs: [x * 2 for x in xs],
]
print(pipeline([1, -2, 3], steps))

print(safe_execute(int, "123"))
print(safe_execute(int, "not-an-int"))

cfg = parse_config(["PORT=8080", "DEBUG=true", "badline"])
print(cfg)

print(bounded_average([1.0, 2.0, 3.0], 0.0, 10.0))

repo = Repository(
    loader=lambda k: {"id": k, "name": f"item-{k}"},
    validator=lambda rec: "id" in rec and "name" in rec
)
print(repo.get("A1"))
