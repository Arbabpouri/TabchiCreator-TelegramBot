from telethon.sync import TelegramClient,events
from telethon.tl.functions.account import UpdateProfileRequest, UpdateUsernameRequest
from telethon.tl.functions.messages import ImportChatInviteRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest
from telethon.tl.functions.channels import InviteToChannelRequest 
from telethon.tl.types import ChannelParticipantsAdmins
from telethon.errors import *
from Database.Database import Database
from math import ceil
from asyncio import sleep
from random import randint
import os

clients =  {}


class Tabchi:
    def __init__(self, PhoneNumber, UserID) -> None:
        self.user_id = UserID
        self.phone_number = PhoneNumber
    
    async def find_data(self):
        data = await Database.get_bot(self.user_id)
        for i in data:
            if str(i) == str(self.phone_number):
                return data[i]
    
    @staticmethod
    async def event_handler(e):
        text = e.raw_text 
        print("checking")
        for pref in ("t.me","@"):
            if(pref in text):
                start = text.find(pref)
                end = text[start:].find(" ")
                link = text[start:start+end]
                print(link)
    async def connect(self):
        data = await Tabchi.find_data(self)
        CL = TelegramClient(
            session= fr"./sessions/{data['NumberPhone']}",
            api_id= data['ApiID'],
            api_hash= data['ApiHash'],
            device_model= data['Device'],
            app_version= data['AppVersion'],
            system_version= data['SystemVersion'],
            lang_code= data['Language']
        )

        clients[str(self.phone_number)] = CL
        client: TelegramClient = clients[str(self.phone_number)]
        await client.connect()
        
        
        if await client.is_user_authorized():
            print("Event handler added:")
            client.add_event_handler(self.event_handler,events.NewMessage())
            await client.catch_up()
            await client.start()
        return True
        
    async def disconnect(self):
        limit = randint(3,6)
        await sleep(limit)
        pn = str(self.phone_number) if not isinstance(self.phone_number,list) else self.phone_number[0]
        client: TelegramClient = clients[pn]
        client.remove_event_handler(self.event_handler)
        await client.disconnect()
        del clients[str(self.phone_number)]
        return True
    
    async def get_pv_dialogs(self):
        client: TelegramClient = clients[str(self.phone_number)]
        pv_dialogs = []
        async for dialog in client.iter_dialogs():
            if str(dialog.message.peer_id).startswith("PeerUser"):
                if dialog.entity.bot == False:
                    pv_dialogs.append(dialog)

        return [True, pv_dialogs]           
    
    async def get_groupe_dialogs(self):
        client: TelegramClient = clients[str(self.phone_number)]
        groupe_dialogs = []
        async for dialog in client.iter_dialogs():
            
            if str(dialog.message.peer_id).startswith("PeerChat"): groupe_dialogs.append(dialog)
            elif str(dialog.message.peer_id).startswith("PeerChannel"):
                check_groupe = await client.get_entity(dialog)
                try:
                    if check_groupe.gigagroup: groupe_dialogs.append(dialog)
                    elif check_groupe.megagroup: groupe_dialogs.append(dialog)
                except:
                    pass

        return [True, groupe_dialogs]
    
    async def stats(self):
        client: TelegramClient = clients[str(self.phone_number)]
        me = await client.get_me()
        getBot = await Database.get_bot(self.user_id)

        bot = getBot[self.phone_number]
                
        return {
            "first_name" : str(me.first_name),
            "last_name" : str(me.last_name) if me.last_name != None else "ندارد",
            "user_id" : int(me.id),
            "username" : str(me.username) if me.username != None else "ندارد",
            "phone" : str(me.phone),
            "uptime" : str(ceil(round(int(int(bot['Uptime'])*24/1440/24)))),
            "type" : str(bot['Type'])
        }
    
    async def change_first_name(self, new_name):
        client: TelegramClient = clients[str(self.phone_number)]
        await client(UpdateProfileRequest(
            first_name= str(new_name)
        ))
        return True
    
    async def change_last_name(self, last_name):
        client: TelegramClient = clients[str(self.phone_number)]
        await client(UpdateProfileRequest(
            last_name= str(last_name)
        ))
        return True
 
    async def change_username(self, new_username):
        client: TelegramClient = clients[str(self.phone_number)]
        await client(UpdateUsernameRequest(str(new_username)))
        return True
 
    async def change_profile(self, photo):
        client: TelegramClient = clients[str(self.phone_number)]
        await client(UploadProfilePhotoRequest(
            file= await client.upload_file(photo)
        ))
        return True
    
    async def change_biography(self, text):
        client: TelegramClient = clients[str(self.phone_number)]
        await client(UpdateProfileRequest(
            about= str(text)
        ))
        return True
                   
    async def join_to_groupe(self, link):
        client: TelegramClient = clients[str(self.phone_number)]
        await client(ImportChatInviteRequest(link))
        return True
    
    async def left_the_groupe(self, group_name):
        client: TelegramClient = clients[str(self.phone_number)]
        dialogs = await Tabchi.get_groupe_dialogs(self)
        for dialog in dialogs[1]:
            if str(dialog.name) == str(group_name):
                await client.delete_dialog(dialog)
                return True
        else:
            return False
    
    async def send(self, list, message):
        client: TelegramClient = clients[str(self.phone_number)]
        message_for_send = await client.send_message('me', message)
        Number, Error = 0, 0
        await sleep(2)
        for i in list:
            try:
                
                await client.send_message(i, message_for_send)
                Number += 1
                await sleep(randint(1,5))
            except Exception as ex:
                Error += 1
        return {
            "status" : True,
            "Sended" : Number,
            "Error" : Error
        }
  
    async def forward(self, list, message):
        client: TelegramClient = clients[str(self.phone_number)]
        message_for_forward = await client.send_message(list[0], message)
        
        while True:
            Number, Error = 0, 0
            await sleep(5)
            for i in list:
                try:
                    await message_for_forward.forward_to(i)
                    Number += 1
                    await sleep(randint(1,6))
                except Exception as ex:
                    print(ex)
                    Error += 1
            break
        return {
            "status" : True,
            "Sended" : Number,
            "Error" : Error
        }
  
    async def pro_send(self, group, message, send_to_admin: bool,already_sent=[],uuid=None,users=[],ft=True):
        print("pro send started")
        client: TelegramClient = clients[str(self.phone_number)]
        message_for_send = await client.send_message('me', message)
        Number, Error = 0, 0
        admins = []
        sent = set()
        users = list(users)
        print(f"{len(users)} User loaded.")
        print(f"{len(already_sent)} already_sent loaded.")
                
                    
        if ft:
            if send_to_admin == False:
                async for i in client.iter_participants(group, filter=ChannelParticipantsAdmins):
                    if uuid and not os.path.exists(uuid):
                        break
                    admins.append(i.id)
            print("Leaching ...")
            print(admins)
            async for i in client.iter_participants(group,aggressive=True):
                if i.username in already_sent: continue
                if i.id in admins: continue
                users.append(i)
            print(f"Leached {len(users)}!")
                    
        await sleep(2)
        print("Sending ...")
        for i in users:
            await sleep(0)
            if not isinstance(i,str):
                if i.username in already_sent: continue
                if i.id in admins: 
                    continue


            if uuid and not os.path.exists(uuid):
                print("cancelled")
                break
            

            try:
                if (isinstance(i,str) and not i.endswith("bot")) or (i.is_self == False and i.bot == False):
                    
                    if Number == 100 or (Error>20):
                        print("done cos 1")
                        return {
                            "status" : True,
                            "Sended" : Number,
                            "Error" : Error,
                            "sent":sent,
                            "users":filter(lambda x:x!=None,map(lambda x:x.username if not isinstance(x,str) else None,users))
                            
                        }
                    await sleep(1)
                    print(f"Sending to {i}")
                    await client.send_message(i, message_for_send)
                    if not isinstance(i,str):
                        sent.add(i.username)
                    else:
                        sent.add(i)

                    Number += 1
            except Exception as ex:
                Error += 1
                print(ex,"when sending")
                
        return {
            "status" : True,
            "Sended" : Number,
            "Error" : Error,
            "sent":sent,
            "users":filter(lambda x:x!=None,map(lambda x:x.username if not isinstance(x,str) else None,users))
        }
    
    async def pro_forward(self, group, message, send_to_admin: bool,already_sent=[]):
        client: TelegramClient = clients[str(self.phone_number)]
        message_for_send = await client.send_message('me', message)
        Number, Error = 0, 0
        users = []
        admins = []
        sent = set()
        
        
        if send_to_admin == False:
            async for i in client.iter_participants(group, filter=ChannelParticipantsAdmins): admins.append(i.id)
                
                    
        async for i in client.iter_participants(group):
            if i.id in already_sent: continue

            users.append(i)
                    
        await sleep(2)
        for i in users:
            if i.id in admins: 
                continue
            
            try:
                if i.is_self == False and i.bot == False:
                    
                    if Number == 100 or (abs(Number-Error)>50):
                        return {
                            "status" : True,
                            "Sended" : Number,
                            "Error" : Error,
                            "sent":sent
                        }
                    
                    await client.forward_messages(i, message_for_send)
                    sent.add(i.id)

                    Number += 1
                    await sleep(randint(1,5))
            except Exception as ex:
                print(ex)
                Error += 1
                
        return {
                "status" : True,
                "Sended" : Number,
                "Error" : Error,
                "sent":sent
            }
    
    async def clear_acc(self):
        client: TelegramClient = clients[str(self.phone_number)]
        async for dialog in client.iter_dialogs():
            await client.delete_dialog(dialog,revoke=True)
            await sleep(randint(1,5))
        return True
  
    async def add_user_to_group(self, group):
        client: TelegramClient = clients[str(self.phone_number)]
        Users = await Tabchi.get_pv_dialogs(self)
        Status = {
            "Add" : 0,
            "Error" : 0
        }
        number = 0
        
        while True:
            try:
                
                
                if Status["Add"] == 50:
                    return Status
                elif number == len(Users):
                    return Status
                
                await client(InviteToChannelRequest(
                    group,
                    Users[1][number]
                ))
                Status["Add"] += 1
                number += 1
                
                                
            except BotGroupsBlockedError:
                Status["Error"] += 1
            
            except InputUserDeactivatedError:
                Status["Error"] += 1
            
            except UserBlockedError	:
                Status["Error"] += 1
            
            except UserChannelsTooMuchError	:
                Status["Error"] += 1
            
            except UserIdInvalidError:
                Status["Error"] += 1
            
            except UserKickedError:
                Status["Error"] += 1
            
            except UserNotMutualContactError:
                Status["Error"] += 1
            
            except UserPrivacyRestrictedError:
                Status["Error"] += 1
    
    async def get_users_in_group(self, group,count=100):
        client: TelegramClient = clients[str(self.phone_number)]
        Users = []
        members = client.iter_participants(group)
        async for i in members:
            Users.append(i)
            if len(Users) == count:
                break
        return Users
    
    async def group_to_group(self, first_group, second_group):
        client: TelegramClient = clients[str(self.phone_number)]
        
        Users = []
        Status = {
            "Add" : 0,
            "Error" : 0
        }
        number = 0
        
        async for i in client.iter_participants(first_group):
            Users.append(i)
        
        while True:
            try:
                
                
                if Status["Add"] == 15:
                    return Status
                elif number == len(Users):
                    return Status
                
                await client(InviteToChannelRequest(
                    second_group,
                    Users[number]
                ))
                Status["Add"] += 1
                number += 1
                                
            except BotGroupsBlockedError:
                Status["Error"] += 1
            
            except InputUserDeactivatedError:
                Status["Error"] += 1
            
            except UserBlockedError	:
                Status["Error"] += 1
            
            except UserChannelsTooMuchError	:
                Status["Error"] += 1
            
            except UserIdInvalidError:
                Status["Error"] += 1
            
            except UserKickedError:
                Status["Error"] += 1
            
            except UserNotMutualContactError:
                Status["Error"] += 1
            
            except UserPrivacyRestrictedError:
                Status["Error"] += 1
        
