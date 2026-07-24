def format_prompt(system_prompt: str, user_prompt: str) -> str:
    """Formats the prompt with an optional system prompt."""
    if system_prompt:
        return f"{system_prompt}\n\nUser: {user_prompt}\nAssistant:"
    return f"User: {user_prompt}\nAssistant:"
