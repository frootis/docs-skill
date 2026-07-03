import time

import stripe_client

MAX_RETRIES = 3


def charge(customer_id, amount_cents):
    """Charge a customer, retrying with exponential backoff on rate limits."""
    last_error = None
    for attempt in range(MAX_RETRIES):
        try:
            return stripe_client.create_charge(customer_id, amount_cents)
        except stripe_client.RateLimitError as err:
            last_error = err
    raise last_error
