from arq.connections import RedisSettings

from app.core.config import settings


class WorkerSettings:
    # functions = []
    redis_settings = RedisSettings.from_dsn(settings.redis_url)
    max_jobs = 10
    job_timeout = 300
    max_tries = 3
