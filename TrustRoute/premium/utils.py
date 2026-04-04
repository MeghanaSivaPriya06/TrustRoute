def calculate_dynamic_premium(base_price, risk_factor_obj):
    """
    Dynamic weekly premium formula:
    final_price = base_price * avg_risk - discount
    """

    avg_risk = risk_factor_obj.total_multiplier()

    price = base_price * avg_risk
    price = price - risk_factor_obj.safe_zone_discount

    if price < 20:
        price = 20  # minimum weekly premium allowed

    return round(price, 2)