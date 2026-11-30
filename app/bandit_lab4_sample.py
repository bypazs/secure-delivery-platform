import hashlib


# Verified False Positive: MD5 used only for non-security cache key
def get_cache_key(payload: bytes) -> str:
    return hashlib.md5(payload).hexdigest()  # nosec B324
