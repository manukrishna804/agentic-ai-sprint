import os
import json
import hashlib
import redis

from dotenv import load_dotenv

load_dotenv()


class CacheService:

    def __init__(self):

        self.ttl = int(os.getenv("REDIS_CACHE_TTL", 3600))

        self.client = redis.Redis(
            host=os.getenv("REDIS_HOST", "localhost"),
            port=int(os.getenv("REDIS_PORT", 6379)),
            db=int(os.getenv("REDIS_DB", 0)),
            decode_responses=True,
            socket_connect_timeout=2,
            socket_timeout=2,
        )

        self.enabled = False

        try:
            self.client.ping()
            self.enabled = True
            print("ShieldAI Redis Cache: Connected")

        except redis.RedisError as error:
            print(f"ShieldAI Redis Cache unavailable: {error}")

    def generate_key(self, prompt, model, mode):

        raw_key = f"{mode}:{model}:{prompt}"

        hashed_key = hashlib.sha256(
            raw_key.encode("utf-8")
        ).hexdigest()

        return f"shieldai:cache:{hashed_key}"

    def get(self, prompt, model, mode):

        if not self.enabled:
            return None

        key = self.generate_key(prompt, model, mode)

        try:
            cached_data = self.client.get(key)

            if cached_data:
                return json.loads(cached_data)

        except (redis.RedisError, json.JSONDecodeError) as error:
            print(f"Cache retrieval error: {error}")

        return None

    def set(self, prompt, model, mode, response):

        if not self.enabled:
            return False

        key = self.generate_key(prompt, model, mode)

        try:
            self.client.setex(
                key,
                self.ttl,
                json.dumps(response)
            )

            return True

        except (redis.RedisError, TypeError) as error:
            print(f"Cache storage error: {error}")
            return False

    def clear(self):

        if not self.enabled:
            return False

        try:
            keys = self.client.keys("shieldai:cache:*")

            if keys:
                self.client.delete(*keys)

            return True

        except redis.RedisError as error:
            print(f"Cache clear error: {error}")
            return False

    def get_stats(self):

        if not self.enabled:
            return {
                "enabled": False,
                "cached_entries": 0
            }

        try:
            keys = self.client.keys("shieldai:cache:*")

            return {
                "enabled": True,
                "cached_entries": len(keys)
            }

        except redis.RedisError:
            return {
                "enabled": False,
                "cached_entries": 0
            }


cache_service = CacheService()