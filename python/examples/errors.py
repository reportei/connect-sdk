from reportei_connect import APIError, Connect, RateLimitError, ValidationError

client = Connect(max_retries=3, timeout=30.0)

try:
    client.customers.create_customer(name="")
except ValidationError as error:
    print(error.error_code, error.errors)  # "validation_error", {"name": [...]}
except RateLimitError as error:
    print(f"retry in {error.retry_after}s")
except APIError as error:
    print(error.status_code, error.error_code, error.message)
