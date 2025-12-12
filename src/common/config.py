import os

def get_env(key: str, required: bool = True) -> str | None:
    v = os.getenv(key)
    if required and not v:
        raise RuntimeError(f"Missing env var: {key}")
    return v
