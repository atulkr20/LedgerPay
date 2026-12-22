## Insufficient funds
A transfer or withdrawal fails if the amount is more than the account balance. No money moves. The API currently returns 500 "Internal Server Error" for this.

## Account not found
A transfer returns 404 if the sender or recipient account does not exist.

## Invalid input
The API returns 400 if the amount is not greater than 0, an account ID is not a valid UUID, or sender and receiver are the same.