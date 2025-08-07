from aiogram import Router, types
from datetime import datetime

from handlers.handle_message import is_limited_context
from storage.memory import MemoryStorage
from config import USER_LIMIT_PER_HOUR
from services.ai import ask_ai, get_response_text

router = Router()
storage: MemoryStorage = None

def init_storage(s: MemoryStorage):
    global storage
    storage = s

def is_limited(user):
    now = datetime.now()
    if user.last_request and (now - user.last_request).seconds < 3600:
        return user.request_count >= USER_LIMIT_PER_HOUR
    user.request_count = 0
    return False

@router.message()
async def handle_message(message: types.Message):

    if "/start" in message.text:
        user_name = message.from_user.first_name
        user = storage.get_user_start(message.from_user.id)

        if is_limited(user):
            await message.answer("Лимит запросов исчерпан. Попробуйте позже.")
            return

        is_limited_context(user)

        user.context.append({"role": "user", "text": message.text})
        storage.update_request(user)
        storage.update_capacity(user)

        ai_resp = "Привет, " + user_name + "!"
        user.context.append({"role": "assistant", "text": ai_resp})

        await message.answer(f"Привет, {user_name}!")
    elif '/tokens' in message.text:
        user = storage.get_user(message.from_user.id)
        user.request_count = 0
        await message.answer("Счетчик запросов обнулен!")

    else:
        user = storage.get_user(message.from_user.id)

        if is_limited(user):
            await message.answer("Лимит запросов исчерпан. Попробуйте позже.")
            return

        is_limited_context(user)

        user.context.append({"role": "user", "text": message.text})
        storage.update_request(user)
        storage.update_capacity(user)

        ai_resp = ask_ai(context=user.context[-10:])
        user.context.append({"role": "assistant", "text": get_response_text(ai_resp)})

        await message.answer(get_response_text(ai_resp))