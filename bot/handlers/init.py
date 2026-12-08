from aiogram import Router

from .start import router as start_router
from .schedule import router as schedule_router


def get_routers() -> list[Router]:
    return [
        start_router,
        schedule_router,
    ]
