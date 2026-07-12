from collections import deque

class RateLimiter:
    """
    A rate limiter tracks requests made by each user and ensures they do not exceed
    a configured number of requests within a given time window. When a request arrives, 
    it should determine wheteher the users is still within their limit and either allow 
    or reject the request.
    """

    def __init__(self, max_requests: int, window_seconds: int):
        self.max_requests = max_requests
        self.window_seconds = window_seconds

        self.requests = {}
        # map the user_id to window of requests
    
    def _evict(self, timestamp, user_requests):
        target_timestamp = timestamp - self.window_seconds
        while user_requests and user_requests[0] < target_timestamp:
            user_requests.popleft()

    def allow(self, user_id: str, timestamp: int) -> bool: 
        # Return True if the request is allowed for the user, False otherwise
        if user_id not in self.requests:
            self.requests[user_id] = deque()
        user_requests = self.requests[user_id]
        # Evict any requests out of window
        self._evict(timestamp, user_requests)
        if len(user_requests) >= self.max_requests:
            return False

        else:
            user_requests.append(timestamp)
            return True



# TODO: Write some test cases
limiter = RateLimiter(3, 5)
assert(limiter.allow("quack_overflow", 1) == True)
assert(limiter.allow("quack_overflow", 2) == True)
assert(limiter.allow("quack_overflow", 4) == True)
assert(limiter.allow("quack_overflow", 5) == False)
assert(limiter.allow("quack_overflow", 7) == True)