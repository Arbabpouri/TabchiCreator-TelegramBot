from pymongo.mongo_client import MongoClient
from telethon.tl.types import PeerUser
from telethon.sync import TelegramClient
from pprint import pprint
# CLIENT
client = MongoClient('mongodb://localhost:27017')

#DB
db = client.dbtc

#COLS
accounts = db.accounts
admins = db.admins
bot_nums = db.bot_nums
channels = db.channels
prices = db.prices

for a in [5283307445, 2056493966]:
    if not admins.find_one({"cid":a}):
        admins.insert_one({"cid":a})

if not prices.find_one():
    prices.insert_one({"Pro" : {
        "Bot" : 150000,
        "30" : 30000,
        "60" : 60000,
        "90" : 90000
    }})

    prices.insert_one({"Normal" : {
        "Bot" : 90000,
        "30" : 15000,
        "60" : 30000,
        "90" : 45000
    }})

if not bot_nums.find_one({}):
    bot_nums.insert_one({
    "Pro": 3,
    "Normal": 3
})

def user_list():
    res = list(map(lambda x:x['cid'],accounts.find()))
    print(res)
    return res
class Database:
    
    # Channels Pack
    async def add_channel(ChannelID):
        if isinstance(ChannelID,int):
            channels.insert_one({"cid":ChannelID})
        else:
            print('ChannelID not int')


    async def del_channel(ChannelID):
        if isinstance(ChannelID,int):
            channels.delete_one({"cid":ChannelID})
        else:
            print('ChannelID not int')


    async def channel_list():
        return list(map(lambda x:x['cid'],channels.find()))



    # Admins Pack
    async def add_admin(UserID):
        if isinstance(UserID, int):
            admins.insert_one({"cid":int(UserID)})
        else:
            print('UserID not int')


    async def del_admin(UserID):
        if isinstance(UserID, int):
            admins.delete_one({"cid":int(UserID)})
        else:
            print('UserID not int')


    async def admin_list():
        return list(map(lambda x:x['cid'],admins.find()))



    # Pont Pack
    async def add_point(UserID, Number):
        if str(UserID).isnumeric() and str(Number).isnumeric():
            accounts.update_one({"cid":int(UserID)},{"$inc":{"Balance":int(Number)}})
        else:
            print('UserID not numeric or Number not int')


    async def del_point(UserID, Number):
        if str(UserID).isnumeric() and str(Number).isnumeric():
            accounts.update_one({"cid":int(UserID)},{"$inc":{"Balance":-int(Number)}})
        else:
            print('UserID not number or Number not number')


    async def add_point_to_all(Number:int,Client:TelegramClient):
        if isinstance(Number, int):
            if accounts.count_documents({})>0:
                upd = accounts.update_many({},{"$inc":{"Balance":int(Number)}})

                for i in list(accounts.find()):
                    try:
                        await Client.send_message(PeerUser(int(i['cid'])), f'shoma {str(Number)} point gereftid')
                    except Exception as ex:
                        print(ex,"apt")
            else:
                return 'nothing'
        else:
            print('Number is not int')


    async def del_point_at_all(Number,Client:TelegramClient):
        if isinstance(Number, int):
            if accounts.count_documents({})>0:
                accounts.update_many({},{"$inc":{"Balance":-int(Number)}})
                for i in list(accounts.find()):
                    await Client.send_message(PeerUser(int(i)), f'az shoma {str(Number)} kam shod')
                return True
            else:
                return 'nothing'
        else:
            print('Number is not int')


    async def check_point(UserID):
        user = accounts.find_one({"cid":int(UserID)}) or {}
        print(f"{UserID} , {user}")


        return int(user.get("Balance",0))


    # User Pack
    async def add_user_to_database(UserID:int):
        print([i for i in accounts.find({})])
        if not accounts.find_one({"cid":int(UserID)}):
            accounts.insert_one({
                'cid':UserID,
                "Balance" : 0,
                "BotNum" : {
                    "Pro" : 0,
                    "Normal" : 0
                },
                "TabchiList" : {}
            })

            print(f"user {UserID} added")
         
            
    async def user_list():
        return list(map(lambda x:int(x['cid']),accounts.find()))


    async def all_informations(UserID):
        return accounts.find_one({"cid":int(UserID)}) or {}
    
    
    # Bot Pack
    async def bot_price(Type:str):

        k = Type.capitalize().strip()
        print("Searching for",k)
        p = prices.find_one({k:{"$exists":True}}) 
        if p:
            return p[k]
        else:
            return"type not True"
    
    async def get_bot(UserID)->list:
        if str(UserID).isnumeric():
            return accounts.find_one({"cid":int(UserID)})['TabchiList']
        else:
            print('UserID not number')
    
    
    async def get_num_bot():
        return bot_nums.find_one({})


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
        
        if int(UserID) in user_list(): 
            tt = "Pro" if str(Type).lower() == "pro"else "Normal"
            accounts.update_one({"cid":int(UserID)},{"$inc": {tt:1},"$set":{f'TabchiList.{PhoneNumber}':{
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
                }}})
            bot_nums.update_one({},{"$inc":{tt:1}})

            
        else:
            return 'user not found'
    
    
    async def delete_bot(UserID, PhoneNumber):
        tb = accounts.find_one({"cid":int(UserID),f"TabchiList.{PhoneNumber}":{"$exists":True}})
        accounts.update_one({"cid":int(UserID),f"TabchiList.{PhoneNumber}":{"$exists":True}},{"$inc":{'Pro':-1},"$unset":{f"TabchiList.{PhoneNumber}":1}})
            #SHOULD CHECK
        bot_nums.update_one({},{"$inc":{tb['TabchiList'][PhoneNumber]['Type']:-1}})
        



    async def deduct_uptime():
        uptime = {
            "24H" : {},
            "12H" : {},
            "6H" : {},
            "3H" : {},
            "End" : {}
        }
        for i in accounts.find():
            
            if (tl:=i.get("TabchiList")) != []:

                for ii in tl:
                    TabchiUptime = tl[str(ii)]['Uptime']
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
                        
                    elif TabchiUptime == 0 and tl[ii]["Notif"] == False:
                        if str(i) not in list(uptime["End"].keys()): uptime["End"][str(i)] = []
                        uptime["End"][str(i)].append(str(ii))
                        tl[str(ii)]["Notif"] = True
                    
                    
                    if TabchiUptime != 0:
                        tl[ii]["Uptime"] -= 1
                        accounts.update_one({f"TabchiList.{ii}":{"$exists":True}},{"$inc":{f"TabchiList.{ii}.Uptime":-1}})
                #SHOULD CHECK

        return uptime
        
    
    async def add_uptime(UserID, PhoneNumber, Value):
        if not str(UserID).isnumeric(): print('error in add_uptime, UserID not number'); return
        if not str(Value).isnumeric(): print('error in add_uptime, Value not number'); return
        if int(UserID) not in list(user_list()): print('error in add_uptime, UserID not found'); return
        accounts.update_one({"cid":int(UserID),"TabchiList.NumberPhone":PhoneNumber},{"$inc":{"TabchiList.$.Uptime":int(Value)},"$set":{"TabchiList.$.Notif":False}})

        return True
    
    
    async def get_numbers_for_check():
        numbers_list = []
        for i in accounts.find():
            if i["TabchiList"] != []:
                for n in i:
                    numbers_list.append(str(n))
        
        return numbers_list
