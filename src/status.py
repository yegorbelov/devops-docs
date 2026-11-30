def format_status(version: str, deployed: bool) -> str:
    details = "temporary"
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"
