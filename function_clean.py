from aiogram import Router, types
from aiogram.filters import Command

from storage.memory import MemoryStorage

router = Router()
storage: MemoryStorage = None

def init_storage_clean(s: MemoryStorage):
    global storage
    storage = s

@router.message(Command(commands=['tokens']))
async def tokens_clean(message: types.Message):
    if '/tokens' in message.text:
        user = storage.get_user(message.from_user.id)
        user.request_count = 0
        await message.answer("Счетчик запросов обнулен!")


@router.message(Command(commands=['clean_context']))
async def context_clear(message: types.Message):
    user = storage.get_user(message.from_user.id)
    user.request_count = 0
    user.context_capacity = 0
    user.context = []
    await message.answer("Контекст беседы очищен!")
