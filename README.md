# invoice-utils-core

Lightweight Python helpers for formatting client invoice line items and totals


## Usage
- `format_amount(amount)` formats a numeric value as a USD currency string.
- `line_total(price, qty)` computes the total for a single invoice row
- Example: `format_amount(1250.5)` returns `"$1,250.50"`.

