from telethon.custom import Message
from telethon.events import CallbackQuery, NewMessage
from modules.database import Database
from modules.handlers.step import Limit
from modules.buttons.text_buttons import BotTextButtonStrings



def manual_base(event) -> bool:

    if (
        isinstance(event, CallbackQuery.Event) and 
        (event.data.decode() == BotTextButtonStrings.start or
        not str(event.sender_id) in Limit.Limit)
    ):

        return True
    
    elif (
        isinstance(event, NewMessage.Event) and
        (event.message.message == BotTextButtonStrings.start or
        not str(event.sender_id) in Limit.Limit)
    ):

        return True
    
    return False

def get_informations_base(event: Message) -> bool:

    if (str(event.sender_id) in Limit.Limit):

        return True
    
    return False

async def admins(event: Message) -> bool:

    if (event.sender_id in await Database.admin_list()):

        return True
    
    return False

def users_move(event: Message) -> bool:

    return manual_base(event)
    
async def admins_move(event: Message) -> bool:

    if (manual_base(event) and await admins(event)):

        return True

    return False

async def admins_get_informations(event):

    if (await admins(event) and get_informations_base(event)):

        return True
    
    return False

def user_get_informations(event):
    
    if (get_informations_base(event)):

        return True
    
    return False

