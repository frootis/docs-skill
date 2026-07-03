"""Thin wrapper around the Stripe HTTP API."""

API_URL = "https://api.stripe.com/v1/charges"


class RateLimitError(Exception):
    """Raised when Stripe returns HTTP 429."""


def create_charge(customer_id, amount_cents):
    raise NotImplementedError("network layer stubbed out in this fixture")
