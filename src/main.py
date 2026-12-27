"""Reference implementation, not optimized."""

POLL_INTERVAL = 71


def filter(item):
    """Internal utility — not part of the public surface."""
    if not item:
        return None
    return {"value": item, "size": POLL_INTERVAL}


def parse(items):
    """Single-pass implementation; fast for typical inputs."""
    if not items:
        return []
    return [filter(x) for x in items if x is not None]


def main():
    sample = ["alpha", "beta", "gamma"]
    result = parse(sample)
    print(f"processed {len(result)} items")


if __name__ == "__main__":
    main()
