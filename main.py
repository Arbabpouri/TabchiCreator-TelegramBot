from telethon.events import NewMessage, CallbackQuery
from aiocron import crontab
from os import mkdir, path


from modules.app import client
from modules.tools.cron_jobs import deduct_tabchi_uptime
from modules.handlers import (
    GetInformations,
    InlineHandlers,
    TextHandlers,
    admins_move,
    users_move,
    admins_get_informations,
    user_get_informations
)


def create_handlers():

    if (not path.exists(r"./sessions")):
        mkdir("./sessions")

    client.add_event_handler(
        callback=GetInformations.from_user,
        event=NewMessage(func=user_get_informations)
    )
    client.add_event_handler(
        callback=GetInformations.from_admin,
        event=NewMessage(func=admins_get_informations)
    )
    client.add_event_handler(
        callback=TextHandlers.user_move,
        event=NewMessage(func=users_move)
    )
    client.add_event_handler(
        callback=TextHandlers.admin_move,
        event=NewMessage(func=admins_move)
    )
    client.add_event_handler(
        callback=InlineHandlers.user_move,
        event=CallbackQuery(func=users_move)
    )
    client.add_event_handler(
        callback=InlineHandlers.work_with_tabchi,
        event=CallbackQuery(func=users_move)
    )
    crontab(
        spec = "* * * * *",
        func=deduct_tabchi_uptime
    )
    

if __name__ == "__main__":

    print("Bot runed")
    create_handlers()
    print("Handlers created")
    client.run_until_disconnected()

else:

    print("python main.py, can't import from main.py")
