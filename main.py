"""One-number, one-reason BTC forecast for next Friday, Dec 18.

The call: $47,640. The reasoning is that the monthly options expiry
should pin price under $48,000, the level sellers rejected Saturday
after nine straight weekly losses.
"""

FORECAST = (
    "BTC $47,640 next Friday, Dec 18: monthly options expiry pins price "
    "under $48,000, the level sellers rejected Saturday after nine "
    "straight weekly losses."
)


def main() -> None:
    """Print the single-line forecast to stdout."""
    print(FORECAST)


if __name__ == "__main__":
    main()
