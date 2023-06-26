from modules.database import Database

async def admins_check(event):
    if event.is_private and event.sender_id in await Database.admin_list() and event.sender_id not in AdminResponsive and event.sender_id not in UserResponsive:
        return True
    else:
        return False


async def users_check(event):
    if event.is_private and event.sender_id not in AdminResponsive and event.sender_id not in UserResponsive:
        return True
    else:
        return False

