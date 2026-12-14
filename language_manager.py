from database import get_user_language, set_user_language


def get_language(user_id: int) -> str:
    return get_user_language(user_id)


def set_language(user_id: int, lang: str):
    set_user_language(user_id, lang)
