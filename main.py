from telethon.events import NewMessage, CallbackQuery
from os import mkdir, path
from logging import warning

from modules.app import client
from modules.handlers import (
    GetInformations,
    InlineHandlers,
    TextHandlers,
    admins_move,
    users_move,
    admins_get_informations,
    user_get_informations
)


def main():

    if (not path.exists(r"./sessions")):
        mkdir("./sessions")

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
        event=NewMessage(func=users_move)
    )
    client.add_event_handler(
        callback=InlineHandlers.work_with_tabchi,
        event=NewMessage(func=users_move)
    )
    client.add_event_handler(
        callback=GetInformations.from_user,
        event=NewMessage(func=user_get_informations)
    )
    client.add_event_handler(
        callback=GetInformations.from_admin,
        event=NewMessage(func=admins_get_informations)
    )

    client.run_until_disconnected()



if __name__ == "__main__":

    main()

else:

    warning("python main.py, can't import from main.py")
