# in the name of god
from json import dumps, loads
from os import path
from telethon.tl.types import PeerUser
from telethon.sync import TelegramClient

FileList = ['AdminList', 'Channels', 'Account', "Prices", "BotNum"]  # file list for create
Data = {}

for i in FileList:  # create files
    if not path.exists(f'Database/Data/{i}.json'):
        File = open(f'Database/Data/{i}.json', 'a+')
        if i == "AdminList":
            File.write(dumps(
                {
                    "Admins" : []
                },
                indent= 4
            ))
            File.close()
        elif i == "Channels":
            File.write(dumps(
                {
                    "ChannelsID" : []
                },
                indent= 4
            ))
            File.close()
        elif i == "Account":
            File.write(dumps(
                {},
                indent= 4
            ))
            File.close()
        elif i == "Prices":
            File.write(dumps(
                {
                    "30" : 30000,
                    "60" : 60000,
                    "90" : 90000
                },
                indent= 4
            ))
            File.close()
        elif i == "BotNum":
            File.write(dumps(
                {
                    "Pro" : 0,
                    "Normal" : 0
                },
                indent= 4
            ))
            File.close()

for i in FileList:  # import data
    Data[i] = loads(open(f'Database/Data/{i}.json', 'r').read())


class Database:
    
    # Channels Pack
    async def add_channel(ChannelID):
        if isinstance(ChannelID,int):
            Data['Channels']['ChannelsID'].append(ChannelID)
            open('Database/Data/Channels.json', 'w').write(dumps(Data["Channels"], indent=4))
        else:
            print('ChannelID not int')


    async def del_channel(ChannelID):
        if isinstance(ChannelID,int):
            Data['Channels']['ChannelsID'].remove(int(ChannelID))
            open('Database/Data/Channels.json', 'w').write(dumps(Data["Channels"], indent=4))
        else:
            print('ChannelID not int')


    async def channel_list():
        ChannelList = Data["Channels"]["ChannelsID"]
        return ChannelList


    # Admins Pack
    async def add_admin(UserID):
        if isinstance(UserID, int):
            Data["AdminList"]["Admins"].append(UserID)
            open('Database/Data/AdminList.json', 'w').write(dumps(Data["AdminList"], indent=4))
        else:
            print('UserID not int')


    async def del_admin(UserID):
        if isinstance(UserID, int):
            Data["AdminList"]["Admins"].remove(UserID)
            open('Database/Data/AdminList.json', 'w').write(dumps(Data["AdminList"], indent=4))
        else:
            print('UserID not int')


    async def admin_list():
        return Data["AdminList"]["Admins"]


    # Pont Pack
    async def add_point(UserID, Number):
        if str(UserID).isnumeric() and str(Number).isnumeric():
            Data["Account"][str(UserID)]["Balance"] += int(Number)
            open('Database/Data/Account.json', 'w').write(dumps(Data["Account"],indent=4))
        else:
            print('UserID not numeric or Number not int')


    async def del_point(UserID, Number):
        if str(UserID).isnumeric() and str(Number).isnumeric():
            Data["Account"][str(UserID)]["Balance"] -= int(Number)
            open('Database/Data/Account.json', 'w').write(dumps(Data['Account'],indent=4))
        else:
            print('UserID not number or Number not number')


    async def add_point_to_all(Number:int,Client:TelegramClient):
        if isinstance(Number, int):
            if list(Data['Account'].keys()) != []:
                for i in list(Data['Account'].keys()):
                    try:
                        await Client.send_message(PeerUser(int(i)), f'shoma {str(Number)} point gereftid')
                        Data['Account'][str(i)]['Balance'] += Number
                    except Exception as ex:
                        print(ex)
                open('Database/Data/Account.json', 'w').write(dumps(Data['Account'],indent=4))
            else:
                return 'nothing'
        else:
            print('Number is not int')


    async def del_point_at_all(Number,Client:TelegramClient):
        if isinstance(Number, int):
            if list(Data['Account'].keys()) != []:
                for i in list(Data['Account'].keys()):
                    Data["Account"][str(i)]["Balance"] -= Number
                    await Client.send_message(PeerUser(int(i)), f'az shoma {str(Number)} kam shod')
                open('Database/Data/Account.json', 'w').write(dumps(Data['Account'],indent=4))
                return True
            else:
                return 'nothing'
        else:
            print('Number is not int')


    async def check_point(UserID):
        if str(UserID) in Data["Account"].keys():
            return Data["Account"][str(UserID)]["Balance"]
        else:
            return 'not found'


    # User Pack
    async def add_user_to_database(UserID:int):
        if str(UserID) not in list(Data["Account"].keys()):
            Data["Account"][str(UserID)] = {
                "Balance" : 0,
                "BotNum" : {
                    "Pro" : 0,
                    "Normal" : 0
                },
                "TabchiList" : {}
            }
            open('Database/Data/Account.json', 'w').write(dumps(Data['Account'], indent=4))
         
            
    async def user_list():
        return Data['Account'].keys()


    async def all_informations(UserID):
        if str(UserID).isnumeric():
            if str(UserID) in list(Data["Account"].keys()):
                return Data["Account"][str(UserID)]
            else:
                return 'not found'
        else:
            print('UserID not int')
    
    
    # Bot Pack
    async def bot_price(Type:str):
        return Data["Prices"]["Pro"] if Type.lower() == "pro" else Data["Prices"]["Normal"] if Type.lower() == "normal" else "type not True"
    
    
    async def get_bot(UserID):
        if str(UserID).isnumeric():
            return Data["Account"][str(UserID)]["TabchiList"]
        else:
            print('UserID not number')
    
    
    async def get_num_bot():
        return Data["BotNum"]


    async def add_tabchi(
            UserID:str,
            ApiID:str,
            ApiHash:str,
            AppVersion:str,
            Divice:str,
            SystemVersion:str,
            Type:str,
            PhoneNumber:str,
            Language:str,
            Uptime:int,
            ):
        
        if str(UserID) in list(Data['Account'].keys()): 
            Data["Account"][str(UserID)]["TabchiList"][str(PhoneNumber)] = {
                "Language": str(Language),
                "AppVersion": str(AppVersion),
                "SystemVersion": str(SystemVersion),
                "Device": str(Divice),
                "NumberPhone": str(PhoneNumber),
                "Type": str(Type),
                "ApiID" : str(ApiID),
                "ApiHash" : str(ApiHash),
                "Uptime" : int(Uptime),
                "Notif" : False
            }
            
            Data["Account"][str(UserID)]["BotNum"]["Pro" if str(Type).lower() == "pro" else "Normal"] += 1 
            open('Database/Data/Account.json', 'w').write(dumps(Data['Account'], indent=4))
            
        else:
            return 'user not found'
    
    
    async def delete_bot(UserID, PhoneNumber):
        tabchi = Data["Account"][str(UserID)]["TabchiList"]
        if str(PhoneNumber) in list(tabchi.keys()):
            if Data["Account"][str(UserID)]["TabchiList"][str(PhoneNumber)]["Type"] == "pro":
                Data["Account"][str(UserID)]["BotNum"]["Pro"] -= 1
            elif Data["Account"][str(UserID)]["TabchiList"][str(PhoneNumber)]["Type"] == "normal":
                Data["Account"][str(UserID)]["BotNum"]["Normal"] -= 1

            del Data["Account"][str(UserID)]["TabchiList"][str(PhoneNumber)]
            
            open('Database/Data/Account.json', 'w').write(dumps(Data['Account'], indent=4))
        
        else:
            print('phone number not found')


    async def deduct_uptime():
        uptime = {
            "24H" : {},
            "12H" : {},
            "6H" : {},
            "3H" : {},
            "End" : {}
        }
        for i in Data["Account"]:
            
            if Data["Account"][str(i)]["TabchiList"] != {}:

                for ii in Data["Account"][str(i)]["TabchiList"]:
                    TabchiUptime = Data["Account"][str(i)]["TabchiList"][str(ii)]["Uptime"]
                    if TabchiUptime == 1440:
                        if str(i) not in list(uptime["24H"].keys()): uptime["24H"][str(i)] = []
                        uptime["24H"][str(i)].append(str(ii))
                        
                    elif TabchiUptime == 720:
                        if str(i) not in list(uptime["12H"].keys()): uptime["12H"][str(i)] = []
                        uptime["12H"][str(i)].append(str(ii))
                        
                    elif TabchiUptime == 360:
                        if str(i) not in list(uptime["6H"].keys()): uptime["6H"][str(i)] = []
                        uptime["6H"][str(i)].append(str(ii))
                        
                    elif TabchiUptime == 180:
                        if str(i) not in list(uptime["3H"].keys()): uptime["3H"][str(i)] = []
                        uptime["3H"][str(i)].append(str(ii))
                        
                    elif TabchiUptime == 0 and Data["Account"][str(i)]["TabchiList"][ii]["Notif"] == False:
                        if str(i) not in list(uptime["End"].keys()): uptime["End"][str(i)] = []
                        uptime["End"][str(i)].append(str(ii))
                        Data["Account"][str(i)]["TabchiList"][str(ii)]["Notif"] = True
                    
                    if TabchiUptime != 0: Data["Account"][str(i)]["TabchiList"][ii]["Uptime"] -= 1

        open('Database/Data/Account.json', 'w').write(dumps(Data['Account'], indent=4))
        return uptime
        
    
    async def add_uptime(UserID, PhoneNumber, Value):
        if not str(UserID).isnumeric(): print('error in add_uptime, UserID not number'); return
        if not str(Value).isnumeric(): print('error in add_uptime, Value not number'); return
        if str(UserID) not in list(Data["Account"].keys()): print('error in add_uptime, UserID not found'); return
        if str(PhoneNumber) not in list(Data["Account"][str(UserID)]["TabchiList"].keys()): print('error in add_uptime, PhoneNumber not found'); return False
        
        Data["Account"][str(UserID)]["TabchiList"][str(PhoneNumber)]["Uptime"] += int(Value)
        Data["Account"][str(UserID)]["TabchiList"][str(PhoneNumber)]["Notif"] = False
        open('Database/Data/Account.json', 'w').write(dumps(Data['Account'], indent=4))
        return True
    
    
    async def get_numbers_for_check():
        numbers_list = []
        for i in Data["Account"]:
            if Data["Account"][i]["TabchiList"] != {}:
                for i in Data["Account"][i]["TabchiList"]:
                    numbers_list.append(str(i))
        
        return numbers_list