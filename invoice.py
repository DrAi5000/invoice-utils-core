def format_amount(amount: float) -> str:
  # Bug: does not enforce 2 decimal places (e.g., 12.5 -> "$12.5")
  return f"${amount}"

def line_total(price: float, qty: int) -> float:
  return round(price * qty, 2)
  
