def explain_decision_gpt(state, action, next_state, reward):
    """
    Returns a simple text explanation of the SARSA agent's decision.
    This version is a placeholder (no GPT API required).
    """
    explanation = (
        f"The agent started with an inventory level of {state}. "
        f"It decided to order {action} units. "
        f"After meeting demand, the new inventory is {next_state}. "
        f"The reward obtained for this step was {reward:.2f}. "
        f"This decision balances ordering cost, holding cost, and shortage cost."
    )
    return explanation
