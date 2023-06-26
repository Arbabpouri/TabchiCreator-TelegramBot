from telethon.errors import ChatAdminRequiredError, UserNotParticipantError
from telethon import Button
from telethon.types import PeerUser, PeerChannel
from telethon.tl.functions.channels import GetFullChannelRequest, GetParticipantRequest

from modules.app import client
from modules.database import Database
from config import Config


async def forced_to_join(UserID, Link=f"https://t.me/{Config['UsernameBot']}?start"):
    Channels_ID = await Database.channel_list()
    if Channels_ID == []:
        return True
    elif str(UserID).isnumeric():
        try:
            NoJoin = []
            for i in Channels_ID:
                try:
                    Channel = await client.get_entity(PeerChannel(i))
                    await client(GetParticipantRequest(Channel, PeerUser(int(UserID))))
                except UserNotParticipantError:
                    ChannelLink = await client(GetFullChannelRequest(Channel))
                    NoJoin.append(ChannelLink.full_chat.exported_invite.link)
                except ChatAdminRequiredError:
                    await Database.del_channel(int(i))
                    Admins = await Database.admin_list()
                    for ii in Admins:
                        await client.send_message(PeerUser(ii), f'چنل با ایدی عددی __{i}__ از لیست چنل ها حذف شد زیرا ربات را از ادمینی دراورده بود')
                    if Channels_ID == []:
                        return True

            if NoJoin != []:
                Buttons, Num = [], 1
                for i in NoJoin:
                    Buttons.append(
                        [Button.url(f'عضویت در کانال {str(Num)}', str(i))])
                    Num += 1
                Buttons.append([Button.url('Ckeck', str(Link))])
                await client.send_message(PeerUser(int(UserID)), 'برای تایید شدن عضو شید', buttons=Buttons)
            else:
                return True
        except Exception as ex:
            print(ex,"ggg3")
    else:
        print('UserID not numeric or type(Channels_ID) is not list')

