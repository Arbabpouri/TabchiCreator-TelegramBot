from telethon.custom import Message

from modules.database import Database
from modules.handlers.step import Limit


def manual_base(event: Message) -> bool:

    if (not str(event.sender_id) in Limit.Limit):

        return True
    
    return False

def get_informations_base(event: Message) -> bool:

    if (str(event.sender_id) in Limit.Limit):

        return True
    
    return False

def admins(event: Message) -> bool:

    if (event.sender_id in Database.admin_list()):

        return True
    
    return False

def users_move(event: Message) -> bool:

    return manual_base(event)
    
def admins_move(event: Message) -> bool:

    if (manual_base(event) and admins(event)):

        return True

    return False

def admins_get_informations(event):

    if (admins(event) and get_informations_base(event)):

        return True
    
    return False

def user_get_informations(event):
    
    if (manual_base(event) and get_informations_base(event)):

        return True
    
    return False
