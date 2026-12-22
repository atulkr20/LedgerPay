## Idempotency key
Every request that moves money needs an Idempotency-Key header. Without it the API returns 400.

## Is it safe to retry
Retry with the same key. If the first request succeeded, the saved response is returned and money does not move twice. A new key counts as a new request.

## Request already processing
A 409 means a request with the same key is still being processed. Wait a few seconds and retry with the same key.