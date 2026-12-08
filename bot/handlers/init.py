from aiogram import Router

from .start import router as start_router
from .schedule import router as schedule_router
from .homework import router as homework_router
from .tutor import router as tutor_router
from .exam import router as exam_router
from .images import router as images_router


def get_routers() -> list[Router]:
    return [
        start_router,
        schedule_router,
        homework_router,
        tutor_router,
        exam_router,
        images_router,
    ]
