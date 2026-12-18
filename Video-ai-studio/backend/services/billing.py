def check_user_credits(user_id: str, required_credits: int = 1) -> bool:
    # Placeholder for Stripe / credit deduction logic
    return True

def deduct_credits(user_id: str, amount: int = 1) -> dict:
    return {"user_id": user_id, "deducted": amount, "status": "ok"}
