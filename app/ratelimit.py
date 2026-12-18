"""Thread-safe in-memory token-bucket rate limiter."""

import math
import threading
import time
from collections.abc import Callable


class RateLimiter:
    """Allow up to per_minute bursts; return 0 if allowed or seconds to wait."""

    def __init__(self, per_minute: int, clock: Callable[[], float] = time.monotonic):
        if per_minute <= 0:
            raise ValueError("per_minute must be positive")
        self.capacity = float(per_minute)
        self.refill_per_second = per_minute / 60.0
        self.clock = clock
        self._lock = threading.Lock()
        self._buckets: dict[str, tuple[float, float]] = {}

    def check(self, key: str) -> int:
        """Return 0 if allowed, otherwise integer seconds until 1 token is available."""
        with self._lock:
            now = self.clock()
            if len(self._buckets) > 10_000:
                self._buckets = {k: v for k, v in self._buckets.items() if now - v[1] < 60}
            last_tokens, last_time = self._buckets.get(key, (self.capacity, now))
            tokens = min(
                self.capacity, last_tokens + (now - last_time) * self.refill_per_second
            )
            if tokens >= 1:
                self._buckets[key] = (tokens - 1, now)
                return 0
            self._buckets[key] = (tokens, now)
            return math.ceil((1 - tokens) / self.refill_per_second)
