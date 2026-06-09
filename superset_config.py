import os

basedir = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = os.environ.get('SUPERSET_SECRET_KEY', 'change_me')

SQLALCHEMY_DATABASE_URI = os.environ.get(
    'DATABASE_URL',
    f"postgresql+psycopg2://{os.environ.get('POSTGRES_USER','superset')}:{os.environ.get('POSTGRES_PASSWORD','superset')}@{os.environ.get('POSTGRES_HOST','postgres')}:{os.environ.get('POSTGRES_PORT','5432')}/{os.environ.get('POSTGRES_DB','superset')}")

CACHE_CONFIG = {
    'CACHE_TYPE': 'RedisCache',
    'CACHE_DEFAULT_TIMEOUT': 300,
    'CACHE_KEY_PREFIX': 'superset_'
}

RESULTS_BACKEND = {
    'class': 'redis.Redis',
    'url': f"redis://{os.environ.get('REDIS_HOST','redis')}:{os.environ.get('REDIS_PORT','6379')}/0",
}

class CeleryConfig:
    BROKER_URL = f"redis://{os.environ.get('REDIS_HOST','redis')}:{os.environ.get('REDIS_PORT','6379')}/1"
    RESULT_BACKEND = RESULTS_BACKEND['url']

CELERY_CONFIG = CeleryConfig
