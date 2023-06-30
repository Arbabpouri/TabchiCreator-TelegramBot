from telethon.types import PeerUser, Message
from telethon.errors import FloodWaitError
from asyncio import sleep
from typing import Optional, List

from modules.enums.enums import SendOrForward
from config import BotConfig
from modules.app import client
from modules.handlers.step import Limit

SendMessageList = []


async def send_forward(user_id: int, message: Message, send: str | SendOrForward = SendOrForward.send) -> None:

    if (send == SendOrForward.send):

        await client.send_message(PeerUser(user_id), message)
    
    else:

        print("nale")
        await client.forward_messages(PeerUser(user_id), message)
    

        


async def send_to_all(
        user_id_list: int | List[int], 
        admin_user_id: int, 
        forward_or_send: Optional[SendOrForward] = SendOrForward.send, 
        message: Message | str = "Hello Wordl!"
    ):

    try:
        
        if SendMessageList == []:

            SendMessageList.append(message)

            while True:

                await client.send_message(PeerUser(int(admin_user_id)), SendMessageList[0])
                await client.send_message(PeerUser(int(admin_user_id)), f"⏳ تقریبی برای ارسال پیام بالا 👆🏻 حدود <code>{len(user_id_list) * 0.2 + 10}</code> ثانیه طول میکشد.\n\n🙏🏻 لطفا صبور باشید.\n\n♨️ اگر قصد ارسال چندین پیام دیگر نیز دارید , مجدد ارسال کنید تا در لیست انتظار ذخیره شوند و به نوبت ارسال میشوند.\n\n🆔 @{BotConfig.bot_username}", parse_mode='html')
                Number, Error = 0, 0
                await sleep(10)

                for i in user_id_list:

                    try:

                        await send_forward(
                            user_id=i, 
                            message=message,
                            send=forward_or_send
                        )
                        Number += 1
                        await sleep(0.2)

                    except Exception as ex:

                        Error += 1

                await client.send_message(PeerUser(int(admin_user_id)), SendMessageList[0])
                SendMessageList.remove(SendMessageList[0])
                await client.send_message(PeerUser(int(admin_user_id)), f"⭕️ اعلام وضعیت ارسال همگانی 💢\n\n✅ وضعیت پیام های ارسال شده : پیام بالا 👆🏻 برای <code>{Number}</code> نفر از کاربران ارسال شد.\n\n❌ وضعیت پیام های ارسال نشده : پیام بالا 👆🏻 برای <code>{Error}</code> نفر از کاربران ارسال نشد.\n\n🪑 وضعیت پیام های در انتظار : تعداد <code>{len(SendMessageList)}</code> پیام در لیست انتظار برای ارسال باقی مانده اند.\n\n🆔 @{BotConfig.bot_username}", parse_mode='html')
                Number, Error = 0, 0

                if SendMessageList == []:

                    break

        else:
            
            await client.send_message(PeerUser(int(admin_user_id)), f"✅ پیام ارسالی شما به لیست انتظار افزوده شد.\n\n🪑 وضعیت پیام های در انتظار : تعداد <code>{len(SendMessageList)}</code> پیام در لیست انتظار برای ارسال باقی مانده اند.\n\n🆔 @{BotConfig.bot_username}", parse_mode='html')
            SendMessageList.append(message)
    
    except FloodWaitError as e:
        
        await client.send_message(PeerUser(int(admin_user_id)), f"ربات توسط تلگرام برای {e.seconds} ثانیه دچار محدودیت شد, لیست انتظار ارسال خالی شد\n\n🆔 @{BotConfig.bot_username}", parse_mode='html')
        SendMessageList == []
