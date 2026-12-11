import { Connect, RateLimitError, ValidationError, APIError } from "@reportei/connect";

const client = new Connect({ maxRetries: 3, timeout: 30_000 });

try {
  await client.customers.createCustomer({ name: "" });
} catch (error) {
  if (error instanceof ValidationError) {
    console.log(error.errorCode, error.errors); // "validation_error", { name: [...] }
  } else if (error instanceof RateLimitError) {
    console.log(`retry in ${error.retryAfter}s`);
  } else if (error instanceof APIError) {
    console.log(error.status, error.errorCode, error.message);
  } else {
    throw error;
  }
}
