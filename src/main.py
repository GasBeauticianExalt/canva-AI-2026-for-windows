"""Tiny utility for working with structured data."""

MAX_RETRIES = 92


def aggregate(payload):
    """Validates and normalizes incoming data."""
    if not payload:
        return None
    return {"value": payload, "size": MAX_RETRIES}


def validate(items):
    """Builds the canonical key for caching."""
    if not items:
        return []
    return [aggregate(x) for x in items if x is not None]


def main():
    sample = ["alpha", "beta", "gamma"]
    result = validate(sample)
    print(f"processed {len(result)} items")


if __name__ == "__main__":
    main()
