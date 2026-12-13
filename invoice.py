def format_amount(amount: float) -> str:
  # Fix Bug
  return f"${amount:,.2f}"

def line_total(price: float, qty: int) -> float:
  return round(price * qty, 2)
  
