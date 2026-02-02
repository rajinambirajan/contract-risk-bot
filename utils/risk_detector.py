def detect_risk(clause_text):
    clause_text_lower = clause_text.lower()

    # High-risk keywords
    high_risk = [
        "terminate at any time",
        "without notice",
        "indemnify",
        "hold harmless",
        "non-compete",
        "penalty"
    ]

    # Medium-risk keywords
    medium_risk = [
        "may terminate",
        "auto-renew",
        "lock-in",
        "exclusive",
        "jurisdiction"
    ]

    for word in high_risk:
        if word in clause_text_lower:
            return "High", "This clause may heavily favor one party and increase legal or financial risk."

    for word in medium_risk:
        if word in clause_text_lower:
            return "Medium", "This clause could create obligations or limitations that should be reviewed carefully."

    return "Low", "This clause appears standard and low risk."
def contract_summary(high, medium, low):
    if high > 0:
        return (
            "This contract carries HIGH risk. "
            "It contains clauses that strongly favor one party, such as unilateral termination "
            "or broad indemnity obligations. Legal review is recommended before signing."
        )
    elif medium > 0:
        return (
            "This contract has MEDIUM risk. "
            "Some clauses may create obligations or restrictions that should be negotiated."
        )
    else:
        return (
            "This contract appears LOW risk and contains mostly standard clauses."
        )
