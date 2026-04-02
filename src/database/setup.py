from tortoise import Tortoise
from ..config import env

TORTOISE_CONFIG = {
    "connections": {"default": env.DATABASE_URL},
    "apps": {
        "models": {
            "models": ["src.database.models"],
            "default_connection": "default",
        }
    },
    "timezone": env.TZ,
}


async def init_db() -> None:
    await Tortoise.init(config=TORTOISE_CONFIG)
    await Tortoise.generate_schemas(safe=True)


async def close_db() -> None:
    await Tortoise.close_connections()
