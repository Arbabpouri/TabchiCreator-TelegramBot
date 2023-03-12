#          in the name of allah
from config.config import Config
from asyncio import sleep
from Database.Database import Database
import jdatetime
import logging
from source.Tabchi import Tabchi
from math import ceil
from telethon.tl.types import PeerUser, PeerChannel
from telethon.tl.functions.channels import GetParticipantRequest, GetFullChannelRequest
from telethon.errors import *
from telethon.sync import TelegramClient, Button, custom
from telethon.events import NewMessage, CallbackQuery
import aiocron
from os import remove, path, makedirs
from random import randint
from hashing.EncryptDecrypt import Hashing
from re import sub, match
import shutil

logging.basicConfig(filename="log.txt", filemode="a",format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)
# ------------------------------------------------------ Config Bot --------------------------------------------------------------

if not path.exists(r"./sessions"):
    makedirs("sessions")

client = TelegramClient('TabchiCreator', Config["ApiID"], Config["ApiHash"]).start(
    bot_token=Config["Token"],
)




AdminResponsive, UserResponsive, SendMessageList, ForwardMessageList, clients, TabchiLimit, GetPhoneLimit, GetCodeLimit = [], [], [], [], {}, [], [], []

ResponsivePack = {
    "get_phone_number": {},
    "get_code": {},
    "get_informations": {},
    "work_with_bot": [],
    "send_to_admins" : {}
}

# --------------------------------------------------------- tools ------------------------------------------------------------

class Informations:  # informations for login to account
    Informations = [
        {
            "api_id" : "12345678",
            "api_hash" : "your_api_hash_here",
            "device_model" : "G41T-M7",
            "app_version" : "Desktop 4.0.2",
            "system_version" : "Windows 7",
            "lang_code" : "fa",
        },
        {
            "api_id" : "12345678",
            "api_hash" : "your_api_hash_here",
            "device_model" : "Samsung Galaxy A51",
            "app_version" : "Android 8.6.2",
            "system_version" : "11 R? (30)",
            "lang_code" : "en",
        }
    ]

        # Device for add ⬇️
        
        # {
        #     "device_model": "Samsung Galaxy A51",
        #     "app_version": "Android 8.6.2",
        #     "system_version": "11 R? (30)",

        # },
        # {
        #     "device_model": "Inspiron N5040",
        #     "app_version": "Desktop 4.0.1",
        #     "system_version": "Windows 10",

        # },
        # {
        #     "device_model": "G41T-M7",
        #     "app_version": "Desktop 4.0.2",
        #     "system_version": "Windows 7",

        # },
        # {
        #     "device_model": "Samsung Galaxy A53 5G",
        #     "app_version": "Android 8.7.4",
        #     "system_version": "12 S? (31)",

        # },
        # {
        #     "device_model": "G41T-M7",
        #     "app_version": "Desktop 4.0.1",
        #     "system_version": "Windows 8.1",

        # },
        # {
        #     "device_model": "Samsung Galaxy A21s",
        #     "app_version": "Android 8.7.4",
        #     "system_version": "12 S? (31)",

        # },
        # {
        #     "device_model": "OnePlusONEPLUS A5010",
        #     "app_version": "Android 5.2.1",
        #     "system_version": "SDK 27",

        # },
        # {
        #     "device_model": "Jelly Bean",
        #     "app_version": "Android 4.2.0",
        #     "system_version": "MR1 (17)",

        # },
    # --------------------------------------------
    # LangCode for add ⬇️ 
    #     "fa",
    #     "en",
    #     "ru",
    #     "de",
    #     "zh"
    # 

last_inform, last_api = None, None

class Generator:  # login to account
    def __init__(self, PhoneNumber) -> None:
        self.phone_number = PhoneNumber
    
    async def select_informations(self):
        global last_inform
        while True:
            random = randint(0, len(Informations.Informations) - 1)
            if random == last_inform:
                pass
            else:
                last_inform = random
                return last_inform
   
    async def send_code_request(self, Type, UserID):
        if str(Type).lower() not in ["pro", "normal"] or not str(UserID).isnumeric():
            return "BadType"

        if str(self.phone_number) not in list(clients.keys()):

            random_device = await Generator(self.phone_number).select_informations()
            api_id = int(Informations.Informations[random_device]["api_id"])
            api_hash = str(Informations.Informations[random_device]["api_hash"])
            device = str(Informations.Informations[random_device]["device_model"])
            app_version = str(Informations.Informations[random_device]["app_version"])
            system_version = str(Informations.Informations[random_device]["system_version"])
            lang_code = str(Informations.Informations[random_device]["lang_code"])

            try:
                clients[str(self.phone_number)] = {
                    "app": TelegramClient(
                        session=str(self.phone_number),
                        api_id=api_id,
                        api_hash=api_hash,
                        device_model=device,
                        app_version=app_version,
                        system_version=system_version,
                        lang_code=lang_code
                    ),
                    "user_id": int(UserID),
                    "api_id": api_id,
                    "api_hash": api_hash,
                    "device_model": device,
                    "app_version": app_version,
                    "system_version": system_version,
                    "lang_code": lang_code,
                    "type": str(Type)
                }
            except Exception as ex:
                print(ex)
                try:
                    if str(self.phone_number) in list(clients.keys()): del clients[str(self.phone_number)]
                    remove(f"{self.phone_number}.session")
                except:
                    pass
                return ['error', ex]
                
        else:
            return ['agien']
        try:
            await clients[str(self.phone_number)]["app"].connect()
            request = await clients[str(self.phone_number)]["app"].send_code_request(phone=str(self.phone_number))
            clients[str(self.phone_number)]["phone_code_hash"] = request.phone_code_hash
            await clients[str(self.phone_number)]["app"].disconnect()
            return True
        except PhoneNumberInvalidError:
            await clients[str(self.phone_number)]["app"].disconnect()
            del clients[str(self.phone_number)]
            try:
                remove(f"{self.phone_number}.session")
            except :
                pass
            return "PhoneNumberInvalidError"
        except PhoneNumberBannedError:
            await clients[str(self.phone_number)]["app"].disconnect()
            del clients[str(self.phone_number)]
            try:
                remove(f"{self.phone_number}.session")
            except :
                pass
            return "PhoneNumberBannedError"
        except PhoneNumberFloodError:
            await clients[str(self.phone_number)]["app"].disconnect()
            del clients[str(self.phone_number)]
            try:
                remove(f"{self.phone_number}.session")
            except :
                pass
            return "PhoneNumberFloodError"
        except FloodWaitError:
            await clients[str(self.phone_number)]["app"].disconnect()
            del clients[str(self.phone_number)]
            try:
                remove(f"{self.phone_number}.session")
            except :
                pass
            return "PhoneNumberFloodError"
        except Exception as ex:
            try:
                remove(f"{self.phone_number}.session")
            except :
                pass
            await clients[str(self.phone_number)]["app"].disconnect()
            return ['error', ex]

    async def create_tabchi(self, Code):
        if not str(Code).isnumeric and len(int(Code)) != 5:
            return 'BadCode'
        if str(self.phone_number) in list(clients.keys()):

            try:
                await clients[str(self.phone_number)]["app"].connect()
                await clients[str(self.phone_number)]["app"].sign_in(
                    phone=str(self.phone_number),
                    code=int(Code),
                    phone_code_hash=str(clients[str(self.phone_number)]["phone_code_hash"])
                )

                # Add tabchi to database
                await Database.add_tabchi(
                    UserID=clients[str(self.phone_number)]["user_id"],
                    ApiID=clients[str(self.phone_number)]["api_id"],
                    ApiHash=clients[str(self.phone_number)]["api_hash"],
                    AppVersion=clients[str(self.phone_number)]["app_version"],
                    SystemVersion=clients[str(self.phone_number)]["system_version"],
                    Divice=clients[str(self.phone_number)]['device_model'],
                    Type=clients[str(self.phone_number)]["type"],
                    PhoneNumber=str(self.phone_number),
                    Language=clients[str(self.phone_number)]["lang_code"],
                    Uptime=43200,
                )
                await clients[str(self.phone_number)]["app"].disconnect()
                shutil.copyfile(fr"{self.phone_number}.session", fr"./sessions/{self.phone_number}.session")
                remove(fr"{self.phone_number}.session")
                del clients[str(self.phone_number)]

                return True

            except SessionPasswordNeededError:
                await clients[str(self.phone_number)]["app"].disconnect()
                del clients[str(self.phone_number)]
                try:
                    remove(f"{self.phone_number}.session")
                except:
                    pass
                return "NeedPassword"

            except PhoneCodeEmptyError:
                await clients[str(self.phone_number)]["app"].disconnect()
                return "BadCode"

            except FloodWaitError:
                await clients[str(self.phone_number)]["app"].disconnect()
                del clients[str(self.phone_number)]
                try:
                    remove(f"{self.phone_number}.session")
                except:
                    pass
                return "FloodWait"

            except Exception as ex:
                del clients[str(self.phone_number)]
                try:
                    await clients[str(self.phone_number)].log_out()
                except :
                    pass
                try:
                    await clients[str(self.phone_number)]["app"].disconnect()
                except :
                    pass
                try:
                    remove(f"{self.phone_number}.session")
                except:
                    pass
                return ['error', ex]

        else:
            try:
                remove(f"{self.phone_number}.session")
            except :
                pass
            return 'ClientNotFound'


class Buttons:  # all bot buttons

    CreatorPanel = [
        [Button.text('👥 آمار ربات 👥', resize=True, single_use=True)],
        [Button.text('📍 بخش چنل 📍', resize=True, single_use=True), Button.text('🪄 بخش ادمین 🪄', resize=True, single_use=True)],
        [Button.text('🪩 بخش کاربر 🪩', resize=True, single_use=True), Button.text('📣 پیام رسانی 📣', resize=True, single_use=True)],
        [Button.text('❌ بستن پنل مدیر ❌', resize=True, single_use=True)]
    ]

    AdminPanel = [
        [Button.text('💥 افزودن ادمین 💥', resize=True, single_use=True), Button.text('🫧 حذف ادمین 🫧', resize=True, single_use=True)],
        [Button.text('❄️ لیست ادمین ها ❄️', resize=True, single_use=True)],
        [Button.text('🔙 برگشت 🔙', resize=True, single_use=True)]
    ]

    UserPanel = [
        [Button.text('🌬 سکه همگانی 🌬', resize=True, single_use=True), Button.text('💧 کم کردن سکه کل 💧', resize=True, single_use=True)],
        [Button.text('🎊 ارسال سکه 🎊', resize=True, single_use=True), Button.text('✂️ کم کردن سکه ✂️', resize=True, single_use=True)],
        [Button.text('💢 مشخصات کامل کاربر 💢', resize=True, single_use=True)],
        [Button.text('🔙 برگشت 🔙', resize=True, single_use=True)]
    ]

    ChannelPanel = [
        [Button.text('🧮 افزودن چنل 🧮', resize=True, single_use=True),Button.text('🖇 حذف چنل 🖇', resize=True, single_use=True)],
        [Button.text('🗂 لیست چنل ها 🗂', resize=True, single_use=True)],
        [Button.text('🔙 برگشت 🔙', resize=True, single_use=True)]
    ]

    SenderPanel = [
        [Button.text("📎 فوروارد همگانی", resize=True, single_use=True), Button.text("🖇 پیام همگانی", resize=True, single_use=True)],
        [Button.text("🔙 برگشت 🔙", resize=True, single_use=True)]
    ]

    CancelProcec = [
        [Button.text("❌ کنسل کردن ❌", resize=True, single_use=True)]
    ]

    StartMenu = [
        [Button.text('🛠 ساخت ربات جدید 🛠', resize=True, single_use=True)],
        [Button.text('🔐 حساب کاربری', resize=True, single_use=True),
         Button.text('🤖 ربات های من', resize=True, single_use=True)],
        [Button.text('🛍 فروشگاه', resize=True, single_use=True), Button.text('🛒 خرید اکانت', resize=True, single_use=False)],
        [Button.text('📑 راهنما', resize=True, single_use=True),Button.text('⚖️ قوانین', resize=True, single_use=True)],
        [Button.text('☎️ پشتیبانی', resize=True, single_use=False)]
    ]

    ChoiceBot = [
        [Button.text('🎖 تبچی پرو', resize=True, single_use=True), Button.text('🏅 تبچی معمولی', resize=True, single_use=True)],
        [Button.text('◀️ برگشت', resize=True, single_use=True)]
    ]
    
    ShopItem = [
        [Button.inline('🤖 خرید ربات', 'BuyBot'), Button.inline('🔋 شارژ پنل', 'SharjPanel')],
        [Button.inline('♻️ تمدید ربات', 'ExtensionBot')]
    ]
    
    BuyBotMenu = [
        [Button.inline('📨 ربات تبچی', 'BuyTabchi')],
        [Button.inline('🔙 برگشت به قبل', 'BackToShopItem')]
    ]
    
    BuyTabchi = [
        [Button.inline('🎖 تبچی پرو', 'BuyProTabchi'), Button.inline('🏅 تبچی عادی', 'BuyNormalTabchi')],
        [Button.inline('🔙 برگشت به قبل', 'BackToBuyBotMenu')]
    ]
    
    ExtensionMenu = [
        [Button.inline('📨 تمدید تبچی', 'ExtensionTabchi')],
        [Button.inline('🔙 برگشت به قبل', 'BackToShopItem')]
    ]
    
    async def SharjMenu(userId):
        Prices = [25000, 50000, 75000, 100000, 200000, 300000]
        Hash = {}
        
        for i in Prices:
            req = await Hashing.encoder(userId, i)
            Hash[str(i)] = req
        buttons = [
            [Button.url('💰 25,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={Hash["25000"]}'), Button.url('💰 50,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={Hash["50000"]}')],
            [Button.url('💰 75,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={Hash["75000"]}'), Button.url('💰 100,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={Hash["100000"]}')],
            [Button.url('💰 200,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={Hash["200000"]}'), Button.url('💰 300,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={Hash["300000"]}')],
            [Button.inline('💰 مبالغ دلخواه', 'CustomSharj')],
            [Button.inline('🔙 برگشت به قبل', 'BackToShopItem')]
        ]
        return buttons
    
    async def tabchis_list(user_id):
        Bots = await Database.get_bot(user_id)
        if len(Bots) == 0:
            button = [
                [Button.inline('🔙 برگشت به قبل', 'BackToExtensionMenu')]
            ]
            
            return [False, button]
        else:
            button = [
                [Button.inline('🔶 انتخاب تبچی 🔶', '')],
                [Button.inline('شماره', ''), Button.inline('نوع', ''),Button.inline('⏳ اشتراک', ''), Button.inline('انتخاب', '')]
            ]
            
            for i in Bots:
                
                button.append(
                    [
                        Button.inline(str(i)),
                        Button.inline(f"🔅 {str(Bots[i]['Type'])}"),
                        Button.inline(f"⏱ {str(ceil(round(int(Bots[i]['Uptime'])*24/1440/24)))} روز"),
                        Button.inline('☑️ انتخاب', f"SelectTabchiForExtension-{str(i)}-{str(Bots[i]['Type'])}")
                    ]
                )
                
            button.append(
                [
                    Button.inline('🔙 برگشت به قبل', 'BackToExtensionMenu')
                ]
            )
            
            return [True, button]
    
    async def tabchi_extension(phone_number, bot_type):
        button = [
            [Button.inline('🌞 30 روز', f'Extension-30-{phone_number}-{bot_type}')],
            [Button.inline('🌞 60 روز', f'Extension-60-{phone_number}-{bot_type}')],
            [Button.inline('🌞 90 روز', f'Extension-90-{phone_number}-{bot_type}')],
            [Button.inline('🔙 برگشت به قبل', 'BackToTabchiList')]
        ]
        
        return button


class TabchiKeyboard:  # tabchi key board
    def __init__(self, ID: str, Type) -> None:
        self.id = ID
        self.type = Type
    async def normal_keyboard(self):
        return [
            [Button.inline("⚙️ پنل مدیریت اکانت", f"ConfigAccPanel-{self.id}-{self.type}")]
        ]

    async def pro_main_panel(self):
        return [
            [Button.inline("✍️ پنل ارسال به پیوی", f"SendToGroupeMemberPanel-{self.id}-{self.type}"), Button.inline("👥 پنل گروه به گروه", f"GroupToGropPanel-{self.id}-{self.type}")],
            [Button.inline("⚙️ پنل مدیریت اکانت", f"ConfigAccPanel-{self.id}-{self.type}")],
            [Button.inline("🔙 برگشت", "BackToBotList")]
        ]


    async def config_acc_panel(self):
        return[
            [Button.inline("🌄 تنظیم پروف", f"AddProfile-{self.id}-{self.type}"), Button.inline("✍️ تنظیم بیو", f"ChangeBio-{self.id}-{self.type}"), Button.inline("🆔 تنظیم یوزرنیم", f"ChangeUserName-{self.id}-{self.type}")],
            [Button.inline("📊 آمار", f"Amar-{self.id}-{self.type}"), Button.inline("🗄 اطلاعات اکانت", f"Informations-{self.id}-{self.type}")],
            [Button.inline("👤 تغییر نام", f"ChangeName-{self.id}-{self.type}"), Button.inline("👨‍👩‍👦 تغییر نام خانوادگی", f"ChangeLastName-{self.id}-{self.type}")],
            [Button.inline("🗑 پاکسازی اکانت", f"ClearAcc-{self.id}-{self.type}")],
            [Button.inline("➕عضویت در گروه", f"JoinToGroup-{self.id}-{self.type}"), Button.inline("➖ خروج از گروه", f"LeftTheGroupe-{self.id}-{self.type}")],
            [Button.inline("🫂  افزودن اعضای پیوی به گروه",f"AddMemberToGroupe-{self.id}-{self.type}")],
            [Button.inline("🌐 ارسال به همه", f"SendToAll-{self.id}-{self.type}"), Button.inline("🌐 فوروارد به همه", f"ForwardToAll-{self.id}-{self.type}")],
            [Button.inline("🔷 ارسال به پیوی ها", f"SendToAllPvs-{self.id}-{self.type}"), Button.inline("🔶 فوروارد به پیوی ها", f"ForwardToAllPvs-{self.id}-{self.type}")],
            [Button.inline("🔹 ارسال به گروه ها", f"SendToAllGroups-{self.id}-{self.type}"), Button.inline("🔸 فوروارد به گروه ها", f"ForwardToAllGroups-{self.id}-{self.type}")],
            [Button.inline("🔙 برگشت", f"BackToMenu-{self.id}-{self.type}")]
        ]
    

    async def pro_send_to_group_member_panel(self):
        
        return [
            [Button.inline('👥 اعضای فعال گروه', f'MemberListInGroup-{self.id}-{self.type}')],
            [Button.inline('✉️ ارسال به اعضای فعال گروه', f'SendToMemberGroupStart-{self.id}-{self.type}'), Button.inline('✉️ فوروراد به اعضای فعال گروه', f'ForwardToMemberGroupStart-{self.id}-{self.type}')],
            [Button.inline(f'👨‍💻 ارسال به ادمین : {"❌" if ResponsivePack["send_to_admins"][self.id] == False else "✅"}', f'SendToAdminStatus-{self.id}-{self.type}')],
            [Button.inline("🔙 برگشت", f"BackToMenu-{self.id}-{self.type}")]
        ]
        
    async def pro_group_to_group_panel(self):
        return [
            [Button.inline('👁‍🗨 پنل گروه به گروه', f'GroupToGroupStart-{self.id}-{self.type}')],
            [Button.inline("🔙 برگشت", f"BackToMenu-{self.id}-{self.type}")]
        ]


# ---------------------------------------------------- Creator pack ------------------------------------------------------------
async def is_phone(phone: str):
    phone = sub("\s+", "" ,phone.strip())
    if match(r"^\+989[0-9]{9}$", phone):
        return [True,phone]
    elif match(r"^989[0-9]{9}$", phone):
        return [True, f"+{phone}"]
    elif match(r"^09[0-9]{9}$", phone):
        return [True, f"+98{phone[1::]}"]
    elif match(r"^9[0-9]{9}$", phone):
        return [True, f"+98{phone}"]
    
    else:
        return [False]
    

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
            print(ex)
    else:
        print('UserID not numeric or type(Channels_ID) is not list')


async def send_to_all(Admin_User_ID, MessageForSend, UserIDList):
    try:
        if SendMessageList == []:
            SendMessageList.append(MessageForSend)
            while True:
                await client.send_message(PeerUser(int(Admin_User_ID)), SendMessageList[0])
                await client.send_message(PeerUser(int(Admin_User_ID)), f"⏳ تقریبی برای ارسال پیام بالا 👆🏻 حدود <code>{len(UserIDList) * 0.2 + 10}</code> ثانیه طول میکشد.\n\n🙏🏻 لطفا صبور باشید.\n\n♨️ اگر قصد ارسال چندین پیام دیگر نیز دارید , مجدد ارسال کنید تا در لیست انتظار ذخیره شوند و به نوبت ارسال میشوند.\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
                Number, Error = 0, 0
                await sleep(10)
                for i in UserIDList:
                    try:
                        await client.send_message(PeerUser(int(i)), SendMessageList[0])
                        Number += 1
                        await sleep(0.2)
                    except Exception as ex:
                        Error += 1
                await client.send_message(PeerUser(int(Admin_User_ID)), SendMessageList[0])
                SendMessageList.remove(SendMessageList[0])
                await client.send_message(PeerUser(int(Admin_User_ID)), f"⭕️ اعلام وضعیت ارسال همگانی 💢\n\n✅ وضعیت پیام های ارسال شده : پیام بالا 👆🏻 برای <code>{Number}</code> نفر از کاربران ارسال شد.\n\n❌ وضعیت پیام های ارسال نشده : پیام بالا 👆🏻 برای <code>{Error}</code> نفر از کاربران ارسال نشد.\n\n🪑 وضعیت پیام های در انتظار : تعداد <code>{len(SendMessageList)}</code> پیام در لیست انتظار برای ارسال باقی مانده اند.\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
                Number, Error = 0, 0
                if SendMessageList == []:
                    break

        else:
            await client.send_message(PeerUser(int(Admin_User_ID)), f"✅ پیام ارسالی شما به لیست انتظار افزوده شد.\n\n🪑 وضعیت پیام های در انتظار : تعداد <code>{len(SendMessageList)}</code> پیام در لیست انتظار برای ارسال باقی مانده اند.\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
            SendMessageList.append(MessageForSend)
    except FloodWaitError as e:
        await client.send_message(PeerUser(int(Admin_User_ID)), f"ربات توسط تلگرام برای {e.seconds} ثانیه دچار محدودیت شد, لیست انتظار ارسال خالی شد\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
        SendMessageList == []


async def forward_to_all(Admin_User_ID, MessageForSend, UserIDList):
    try:
        if ForwardMessageList == []:
            ForwardMessageList.append(MessageForSend)
            while True:
                Number, Error = 0, 0
                await client.send_message(PeerUser(int(Admin_User_ID)), ForwardMessageList[0])
                await client.send_message(PeerUser(int(Admin_User_ID)), f"⏳ تقریبی برای ارسال پیام بالا 👆🏻 حدود <code>{len(UserIDList) * 5 + 10}</code> ثانیه طول میکشد.\n\n🙏🏻 لطفا صبور باشید.\n\n♨️ اگر قصد ارسال چندین پیام دیگر نیز دارید , مجدد ارسال کنید تا در لیست انتظار ذخیره شوند و به نوبت ارسال میشوند.\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
                await sleep(10)
                async for i in UserIDList:
                    try:
                        await client.forward_messages(PeerUser(int(i)), ForwardMessageList[0])
                        Number += 1
                        await sleep(5)
                    except Exception as ex:
                        Error += 1
                await client.send_message(PeerUser(int(Admin_User_ID)), ForwardMessageList[0])
                ForwardMessageList.remove(ForwardMessageList[0])
                await client.send_message(PeerUser(int(Admin_User_ID)), f"⭕️ اعلام وضعیت فوروارد همگانی 💢\n\n✅ وضعیت پیام های ارسال شده : پیام بالا 👆🏻 برای <code>{Number}</code> نفر از کاربران ارسال شد.\n\n❌ وضعیت پیام های ارسال نشده : پیام بالا 👆🏻 برای <code>{Error}</code> نفر از کاربران ارسال نشد.\n\n🪑 وضعیت پیام های در انتظار : تعداد <code>{len(ForwardMessageList)}</code> پیام در لیست انتظار برای ارسال باقی مانده اند.\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
                Number, Error = 0, 0
                if ForwardMessageList == []:
                    break

        else:
            await client.send_message(PeerUser(int(Admin_User_ID)), f"✅ پیام ارسالی شما به لیست انتظار افزوده شد.\n\n🪑 وضعیت پیام های در انتظار : تعداد <code>{len(ForwardMessageList)}</code> پیام در لیست انتظار برای ارسال باقی مانده اند.\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
            ForwardMessageList.append(MessageForSend)
    except FloodWaitError as e:
        await client.send_message(PeerUser(int(Admin_User_ID)), f"ربات توسط تلگرام برای {e.seconds} ثانیه دچار محدودیت شد, لیست انتظار فوروارد خالی شد\n\n🆔 @{Config['UsernameBot']}", parse_mode='html')
        ForwardMessageList == []


async def second_to_date(Time: float):
    ElapsedTime = {
        "D": 0,
        "H": 0,
        "M": 0,
        "S": 0
    }
    Date = Time / 60
    while True:
        if Date >= 1440:
            ElapsedTime["D"] += 1
            Date -= 1440

        elif Date < 1440 and Date >= 60:
            ElapsedTime["H"] += 1
            Date -= 60

        elif Date < 60 and Date > 1:
            ElapsedTime["M"] += 1
            Date -= 1

        elif Date < 1:
            ElapsedTime["S"] = round(Date * 60)
            return ElapsedTime


@client.on(NewMessage(pattern='پنل', func=admins_check))
async def admin_panel(event):
    await client.send_message(event.sender_id, 'Welcome to panel', buttons=Buttons.CreatorPanel)


@client.on(NewMessage(pattern='👥 آمار ربات 👥', func=admins_check))
async def members(event):
    BotNum = await Database.get_num_bot()
    await client.send_message(event.sender_id, f"""👋 سلام {event.chat.first_name} خسته نباشی
💢 امار ربات شما تا این لحظه برابر است با: ⬇️

👥 - تعداد ممبر : <code>{str(len(await Database.user_list()))}</code>
🫂 - تعداد ادمین ها :  <code>{str(len(await Database.admin_list()))}</code>
🎖 - تعداد ربات های نسخه پروِ ساخته شده : <code>{BotNum['Pro']}</code>
🏅 - تعداد ربات های نسخه معمولیِ ساخته شده : <code>{BotNum['Normal']}</code>
🗣 - تعداد چنل های قفل شده : <code>{str(len(await Database.channel_list()))}</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>
🆔 @{Config['UsernameBot']}
""", buttons=Buttons.CreatorPanel, parse_mode='html')
    BotNum = 0

# ----------------------------------------------------- Channel pack ----------------------------------------------------------


@client.on(NewMessage(pattern='📍 بخش چنل 📍', func=admins_check))
async def channel_menu(event):
    await client.send_message(event.sender_id, "به بخش چنل خوش امدید!\nچه کاری میتونم براتون بکنم ؟", buttons=Buttons.ChannelPanel)


@client.on(NewMessage(pattern='🧮 افزودن چنل 🧮', func=admins_check))
async def add_channel(event):
    await client.send_message(event.sender_id, f"🌹 خب ببین {event.chat.first_name} کامل گوش بده ببین چی میگم.😎\n✅ برای افزودن قفل چنل باید این کاراییو که میگم  به درستی انجام بدی وگرنه نمیتونم کمکت کنم و شرمندت میشم.😢\n1️⃣ اولین کار اینه که منو (رباتو) توی چنلی که میخوای قفل شه ادمین کنی.\n2️⃣ دومین مرحله اینه که یه پیام (ترجیحا به صورت متن باشه) از همون چنل که منو ادمین کردی توش برام بفرستی تا بتونم مشخصاتشو در بیارم و قفل شم روش.\n3️⃣ قفل میشم روش و میتونی لذت ببری.\n🔴 #تذکر = یادت نره ربات رو از ادمینی در نیاری وگرنه از لیست چنلای قفل شده پاکش میکنم.🔴\n🆔 @{Config['UsernameBot']}", buttons=Buttons.CancelProcec)
    AdminResponsive.append(event.sender_id)
    # give chat id for add to database

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def GiveChannelForAdd(event2):
        if event2.message.message == event.message.message or event.sender_id != event2.sender_id:
            return False
        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(GiveChannelForAdd)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event2.sender_id, "عملیات کنسل شد\n\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.CreatorPanel)
        elif event2.fwd_from:
            try:
                Channels = await Database.channel_list()
                if int(event2.fwd_from.from_id.channel_id) not in Channels:
                    Link = await client(GetFullChannelRequest(PeerChannel(int(event2.fwd_from.from_id.channel_id))))
                    if Link.full_chat.admins_count != None:
                        client.remove_event_handler(GiveChannelForAdd)
                        await Database.add_channel(int(event2.fwd_from.from_id.channel_id))
                        AdminResponsive.remove(event2.sender_id)
                        await client.send_message(event2.sender_id, f"کانال با ایدی عددی {event2.fwd_from.from_id.channel_id} و لینک {Link.full_chat.exported_invite.link} به لیست چنل های قفل شده اضافه شد :)\n\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.CreatorPanel)
                    else:
                        await client.send_message(event2.sender_id, "رفیق مثل اینکه منو ادمین کانال نکردی\nلطفا اول منو ادمین کن بعد پیامو فوروارد کن", buttons=Buttons.CancelProcec)
                else:
                    await client.send_message(event2.sender_id, "🤭 این کانال در لیست کانال های قفل شده هست 🤖", buttons=Buttons.CancelProcec)
            except AttributeError:
                await client.send_message(event2.sender_id, "❌ پیام رو از کانال برام بفرست نه از چیز دیگه , فقط و فقط از کانال مورد نظرت 😐", buttons=Buttons.CancelProcec)
            except ChannelPrivateError:
                await client.send_message(event2.sender_id, "❌ هنوز منو توی چنل ادمین نکردی سلطان\nگفتم بهت که اول تو کانال ادمینم کن بعد فوروارد کن ❌", buttons=Buttons.CancelProcec)

            except Exception as ex:
                print(ex)
        else:
            await client.send_message(event2.sender_id, "❌ جناب برای اضافه کردن کانال به لیست لطفا ابتدا اموزش رو بخونید سپس دست به کار بشید ❌\n⭕️ شما پیام رو از کانال فوروراد نکردید ⭕️", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='🖇 حذف چنل 🖇', func=admins_check))
async def remove_channel(event):
    Pack = {
        "ChannelList": await Database.channel_list(),
        "Channels": "",
        "Num": 0
    }
    if Pack['ChannelList'] != []:
        for i in Pack['ChannelList']:
            Pack['Num'] += 1
            ChannelLink = await client(GetFullChannelRequest(PeerChannel(i)))
            if ChannelLink.full_chat.admins_count != None:
                Pack['Channels'] += f"{Pack['Num']} ) ID : {i} , Link : {ChannelLink.full_chat.exported_invite.link}\n\n"
            else:
                await Database.del_channel(i)
                Pack['ChannelList'].remove(i)
                await client.send_message(event.sender_id, f'چنلی به ایدی عددی {i} از قفل ربات ها برداشته شد زیرا ربات رو ازادمینی دراورده بود')
                if Pack['ChannelList'] == []:
                    await client.send_message(event.sender_id, 'چنلی برای نمایش وجود ندارد')
                    break
        if Pack["ChannelList"] != []:
            await client.send_message(event.sender_id, f"خب یکی ایدی عددی هرکدام از چنل هارا که میخواهید حذف شود وارد کنید\n{Pack['Channels']}", buttons=Buttons.CancelProcec)
            AdminResponsive.append(event.sender_id)
            Pack = 0
            # give channel id for delete from database

            @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
            async def GiveChannelChatIDForDelete(event2):
                if event2.message.message == event.message.message or event2.sender_id != event.sender_id:
                    return False
                elif event2.message.message == "❌ کنسل کردن ❌":
                    AdminResponsive.remove(event2.sender_id)
                    client.remove_event_handler(GiveChannelChatIDForDelete)
                    await client.send_message(event2.sender_id, "عملیات کنسل شد\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.ChannelPanel)
                elif event2.message.message.isnumeric():
                    Channels = await Database.channel_list()
                    if int(event2.message.message) in Channels:
                        client.remove_event_handler(GiveChannelChatIDForDelete)
                        await Database.del_channel(int(event2.message.message))
                        AdminResponsive.remove(event2.sender_id)
                        await client.send_message(event2.sender_id, f"کانال با ایدی عددی {event2.message.message} از لیست کانال های قفل شده حذف شد\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.CreatorPanel)
                    else:
                        await client.send_message(event2.sender_id, "دوست عزیز این ایدی عددی اصلا در لیست وجود ندارد لطفا دقت کنید", buttons=Buttons.CancelProcec)
                else:
                    await client.send_message(event2.sender_id, "لطفا ایدی عددی کانال رو ارسال کنید غیر این چیزی ارسال نکنید", buttons=Buttons.CancelProcec)
        else:
            await client.send_message(event.sender_id, "چنلی برای حذف کردن وجود ندارد جناب", buttons=Buttons.CancelProcec)
    else:
        await client.send_message(event.sender_id, "چنلی برای حذف کردن وجود ندارد جناب", buttons=Buttons.ChannelPanel)


@client.on(NewMessage(pattern='🗂 لیست چنل ها 🗂', func=admins_check))
async def channels_list(event):
    Pack = {
        "ChannelList": await Database.channel_list(),
        "Channels": "",
        "Num": 0
    }
    if Pack['ChannelList'] != []:
        for i in Pack['ChannelList']:
            Pack['Num'] += 1
            ChannelLink = await client(GetFullChannelRequest(PeerChannel(i)))
            if ChannelLink.full_chat.admins_count != None:
                Pack['Channels'] += f"{Pack['Num']} ) ID : {i} , Link : {ChannelLink.full_chat.exported_invite.link}\n\n"
            else:
                await Database.del_channel(i)
                await client.send_message(event.sender_id, f'چنلی به ایدی عددی {i} از قفل ربات ها برداشته شد زیرا ربات رو ازادمینی دراورده بود')
                if Pack['ChannelList'] == []:
                    await client.send_message(event.sender_id, 'چنلی برای نمایش وجود ندارد')
                    break

        await client.send_message(event.sender_id, str(Pack['Channels']))
        Pack = 0
    else:
        await client.send_message(event.sender_id, "چنلی برای نمایش وجود ندارد")

# ------------------------------------------------------- Admin pack ------------------------------------------------------------


@client.on(NewMessage(pattern='🪄 بخش ادمین 🪄', func=admins_check))
async def admin_menu(event):
    await client.send_message(event.sender_id, 'به بخش ادمین خوش امدید\n\nچه کاری براتون انجام بدم سرورم', buttons=Buttons.AdminPanel)


@client.on(NewMessage(pattern='💥 افزودن ادمین 💥', func=admins_check))
async def add_admin(event):
    await client.send_message(event.sender_id, f"🌹 خب ببین {event.chat.first_name} عزیز , برای اضافه کردن ادمین 2 تا روش داره که الان جفتشو برات توضیح میدم. 🫡\n1️⃣ روش اول ) ایدی عددی کاربر رو بفرستی تا من به ادمینا اضافش کنم. ✅\n🔺 #توجه : باید حتما ایدی عددی رو به صورت عدد بدی نری یوزرنیم رو بفرستی که ناراحت میشم. 🤭\n2️⃣ روش دوم ) یه پیام ازش فوروارد کن برام که اضافش کنم به لیست ادمینا. ✅\n🔺 #توجه : باید کاربر فورواردش باز باشه تا بتونم ایدی عددیشو درارم اگر بسته بهش بگو بازش کنه اگر نمیکنه از روش اول استفاده کن , ماهم اذیت نکن. 😀", buttons=Buttons.CancelProcec)
    AdminResponsive.append(event.sender_id)
    # give admin user id for add to database

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def GetUserIDForAddAdmin(event2: custom.message.Message):
        if event2.message.message == event.message.message or event.sender_id != event2.sender_id:
            return False
        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(GetUserIDForAddAdmin)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event2.sender_id, "عملیات لغو شد\n\nبه پنل بازگشتید", buttons=Buttons.CreatorPanel)
        elif event2.fwd_from:
            try:
                Admins = await Database.admin_list()
                if int(event2.fwd_from.from_id.user_id) not in Admins:
                    client.remove_event_handler(GetUserIDForAddAdmin)
                    await Database.add_admin(int(event2.fwd_from.from_id.user_id))
                    AdminResponsive.remove(event.sender_id)
                    await client.send_message(event2.sender_id, f"ادمین با ایدی عددی {event2.fwd_from.from_id.user_id} به لیست ادمین ها اضافه شد\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.CreatorPanel)
                else:
                    await client.send_message(event2.sender_id, "ایشان در لیست ادمین ها حضور دارد", buttons=Buttons.CancelProcec)

            except AttributeError:
                await client.send_message(event2.sender_id, "اوه یه مشکلی پیش اومد\nمیتونه 2 تا دلیل داشته باشه\n1️⃣ پیام رو از شخص نفرستادی و از جای دیگه فوروارد زدی 🤨\n2️⃣ فوروارد شخص بسته است و نمیشه ایدی عددیشو دراورد , پس پیشنهاد من اینه ایدی عددیشو درار بفرست برام تا اضافش کنم , برای این کار میتونی ازین ربات استفاده کنی 🥹\n🆔 @usinfobot", buttons=Buttons.CancelProcec)

        elif event2.message.message.isnumeric():
            try:
                await client.get_entity(PeerUser(int(event2.message.message)))
                Admins = await Database.admin_list()
                if int(event2.message.message) not in Admins:
                    client.remove_event_handler(GetUserIDForAddAdmin)
                    await Database.add_admin(int(event2.message.message))
                    AdminResponsive.remove(event2.sender_id)
                    await client.send_message(event2.sender_id, f'ادمین با ایدی عددی {str(event2.message.message)} به لیست ادمین ها افزوده شد', buttons=Buttons.CreatorPanel)
                else:
                    await client.send_message(event2.sender_id, "ایشان در لیست ادمین ها حضور دارد قربان", buttons=Buttons.CancelProcec)
            except ValueError:
                await client.send_message(event2.sender_id, "این ایدی عددی متعلق به کسی نیست و فیکه :)", buttons=Buttons.CancelProcec)
        else:
            await client.send_message(event2.sender_id, "جناب لطفا اموزش رو مطالعه کنید دوباره سپس اقدام کنید , یا پیام رو از شخص فوروراد کنید یا ایدی عددی ایشان رو وارد کنید چیزی خارج از این نباشه", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='🫧 حذف ادمین 🫧', func=admins_check))
async def remove_admin(event):
    global DelAdminText
    DelAdminText = event.message.message
    Pack = {
        "AdminsList": await Database.admin_list(),
        "Admins": "",
        "Num": 0,
    }
    if Pack['AdminsList'] != []:
        for i in Pack['AdminsList']:
            Pack['Num'] += 1
            Pack['Admins'] += f"{Pack['Num']} ) User ID : {i}\n\n"
        await client.send_message(event.sender_id, f"از لیست ادمین ها ایدی عددی را انتخاب کرده و ارسال کنی\nتوجه کنید چیز دیگری جز این نباشد\n\n{Pack['Admins']}", buttons=Buttons.CancelProcec)
        AdminResponsive.append(event.sender_id)
        Pack = 0
        # give admin user id for delete from database

        @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
        async def GetAdminUserIDForDelete(event2):
            if event2.message.message == event.message.message or event2.sender_id != event.sender_id:
                return False
            elif event2.message.message == "❌ کنسل کردن ❌":
                client.remove_event_handler(GetAdminUserIDForDelete)
                AdminResponsive.remove(event2.sender_id)
                await client.send_message(event2.sender_id, "عملیات لغو شد\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.CreatorPanel)
            elif event2.message.message.isnumeric():
                Admins = await Database.admin_list()
                if int(event2.message.message) in Admins:
                    client.remove_event_handler(GetAdminUserIDForDelete)
                    await Database.del_admin(int(event2.message.message))
                    AdminResponsive.remove(event2.sender_id)
                    await client.send_message(event2.sender_id, f"ادمین با ایدی عددی {event2.message.message} از لیست ادمین ها حذف شد\n\nبه پنل مدیریت بازگشتید", buttons=Buttons.CreatorPanel)
                else:
                    await client.send_message(event2.sender_id, f"ادمینی با این ایدی عددی اصلا در لیست ادمین ها حضور ندارد قربان", buttons=Buttons.CancelProcec)

            else:
                await client.send_message(event2.sender_id, f"جناب لطفا ایدی عددی رو ارسال کنید و به شکل عدد باشه فقط :|", buttons=Buttons.CancelProcec)

    else:
        await client.send_message(event.sender_id, "ادمینی وجود ندارد")


@client.on(NewMessage(pattern='❄️ لیست ادمین ها ❄️', func=admins_check))
async def admins_list(event):
    Pack = {
        "AdminsList": await Database.admin_list(),
        "Admins": "",
        "Num": 0,
    }
    if Pack['AdminsList'] != []:
        for i in Pack['AdminsList']:
            Pack['Num'] += 1
            Pack['Admins'] += f"{Pack['Num']} ) User ID : {i}\n\n"
        await client.send_message(event.sender_id, Pack['Admins'])
        Pack = 0
    else:
        await client.send_message(event.sender_id, "ادمینی وجود ندارد")

# ------------------------------------------------------- User pack --------------------------------------------------------------


@client.on(NewMessage(pattern='🪩 بخش کاربر 🪩', func=admins_check))
async def user_menu(event):
    await client.send_message(event.sender_id, 'hi bro', buttons=Buttons.UserPanel)


@client.on(NewMessage(pattern='🌬 سکه همگانی 🌬', func=admins_check))
async def send_point_to_all(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "chanta bezanam?", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_number_point_for_add(event2):
        if event2.message.message == event.message.message or event2.sender_id != event.sender_id:
            return False

        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_number_point_for_add)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event2.sender_id, "عملیات اتقال سکه به تمام اعضا کنسل شد", buttons=Buttons.CreatorPanel)

        elif event2.message.message.isnumeric():
            client.remove_event_handler(get_number_point_for_add)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event2.sender_id, "عملیات موفقیت امیز بود", buttons=Buttons.CreatorPanel)
            await Database.add_point_to_all(int(event2.message.message), client)

        else:
            await client.send_message(event2.sender_id, "(عددی مثبت)لطفا مقدار را به صورت عددی وارد کنید", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='💧 کم کردن سکه کل 💧', func=admins_check))
async def deduct_pont_at_all(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "عدد بده کم کنم", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_number_for_deduct_at_all(event2):
        if event2.message.message == event.message.message or event2.sender_id != event.sender_id:
            return False
        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_number_for_deduct_at_all)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event2.sender_id, "به منو برگشتی", buttons=Buttons.CreatorPanel)
        elif event2.message.message.isnumeric():
            client.remove_event_handler(get_number_for_deduct_at_all)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event2.sender_id, "عملیات کسر سکه موفقیت امیز بود", buttons=Buttons.CreatorPanel)
            await Database.del_point_at_all(int(event2.message.message), client)
        else:
            await client.send_message(event2.sender_id, "لطفا به صورت عدد بده", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='🎊 ارسال سکه 🎊', func=admins_check))
async def send_point_for_user(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "به صورت\nUserId:Number", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_userid_for_add_point(event2):
        if event2.message.message == event.message.message or event2.sender_id != event.sender_id:
            return False

        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_userid_for_add_point)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "کنسل شد", buttons=Buttons.CreatorPanel)

        elif len((event2.message.message).split(":")) == 2:
            Message = event2.message.message.split(":")
            UserID, NumberPoint = str(Message[0].replace(
                " ", "")), str(Message[1].replace(" ", ""))
            if UserID.isnumeric() and NumberPoint.isnumeric():
                UserList = await Database.user_list()
                if UserID in UserList:
                    client.remove_event_handler(get_userid_for_add_point)
                    AdminResponsive.remove(event2.sender_id)
                    await Database.add_point(UserID, NumberPoint)
                    await client.send_message(PeerUser(int(UserID)), f"شمار {NumberPoint} سکه گرفتی")
                    await client.send_message(event2.sender_id, "عملیات موفقیت امیز بود", buttons=Buttons.CreatorPanel)
                else:
                    await client.send_message(event2.sender_id, f"یوزر ایدی {UserID} در دیتابیس وجود ندارد", buttons=Buttons.CancelProcec)
            else:
                await client.send_message(event2.sender_id, "فقط با فرمت \nUserID : Number", buttons=Buttons.CancelProcec)
        else:
            await client.send_message(event2.sender_id, "فقط با فرمت \nUserID : Number", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='✂️ کم کردن سکه ✂️', func=admins_check))
async def deduct_point_at_user(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "به صورت\nUserId:Number", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_userid_for_add_point(event2):
        if event2.message.message == event.message.message or event2.sender_id != event.sender_id:
            return False

        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_userid_for_add_point)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "کنسل شد", buttons=Buttons.CreatorPanel)

        elif len((event2.message.message).split(":")) == 2:
            Message = event2.message.message.split(":")
            UserID, NumberPoint = str(Message[0].replace(
                " ", "")), str(Message[1].replace(" ", ""))
            if UserID.isnumeric() and NumberPoint.isnumeric():
                UserList = await Database.user_list()
                if UserID in UserList:
                    client.remove_event_handler(get_userid_for_add_point)
                    AdminResponsive.remove(event2.sender_id)
                    await Database.del_point(UserID, NumberPoint)
                    await client.send_message(PeerUser(int(UserID)), f"شمار {NumberPoint} سکه از دست دادی")
                    await client.send_message(event2.sender_id, "عملیات موفقیت امیز بود", buttons=Buttons.CreatorPanel)
                else:
                    await client.send_message(event2.sender_id, f"یوزر ایدی {UserID} در دیتابیس وجود ندارد", buttons=Buttons.CancelProcec)
            else:
                await client.send_message(event2.sender_id, "فقط با فرمت \nUserID : Number", buttons=Buttons.CancelProcec)
        else:
            await client.send_message(event2.sender_id, "فقط با فرمت \nUserID : Number", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='💢 مشخصات کامل کاربر 💢', func=admins_check))
async def UserStatus(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "♻️ به بخش دریافت کامل اطلاعات کاربر خوش امدید 🔆\n\n‼️ لطفا برای دریافت مشخصات کاربر , آیدی عددی آن را ارسال بفرمایید.", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_userID_for_informations(event2):
        if event2.message.message == event.message.message:
            return False
        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_userID_for_informations)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "🚫 عملیات دریافت اطلاعات کامل شخص کنسل شد🚫\n\n♻️ به پنل مدیر بازگشتید❕", buttons=Buttons.CreatorPanel)
        elif str(event2.message.message).isnumeric():
            if str(event2.message.message) in await Database.user_list():
                client.remove_event_handler(get_userID_for_informations)
                AdminResponsive.remove(event2.sender_id)
                informations = await Database.all_informations(event2.message.message)
                try:
                    get_entity_user = await client.get_entity(PeerUser(int(event2.message.message)))
                except UserDeactivatedError:
                    get_entity_user = False
                if get_entity_user != False:
                    await client.send_message(event2.sender_id, f"""
👨‍💻 مشخصات کاربر به شرح زیر است 👇🏻:
🪄 وضعیت اکانت کاربر : <code>{'فعال ✅'}</code>
✍🏻 نام کاربر : <code>{get_entity_user.first_name}</code>
✍️ نام خانوادگی کاربر : <code>{get_entity_user.last_name if get_entity_user.last_name != None else '⭕️ نام خانوادگی ندارد ⭕️'}</code>
🔪 مهر اسکم : <b>{'ندارد ❌' if get_entity_user.scam == False else 'دارد ✅'}</b>
🚩 زبان برنامه تلگرام کاربر : <code>{get_entity_user.lang_code}</code>
🤙 یوزرنیم کاربر : <b>@{get_entity_user.username if get_entity_user.username != None else '❌ یوزرنیم ندارد ❌'}</b>
🔢 آیدی عددی کاربر : <code>{event2.message.message}</code>
🔋 موجودی کاربر  : <code>{informations['Balance']} تومان</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>

--------------------------------🪬-------------------------------

♻️ به پنل مدیریت بازگشتید ♻️

🆔 @{Config['UsernameBot']}
""", buttons=Buttons.CreatorPanel, parse_mode='html')
                else:
                    await client.send_message(event2.sender_id, f"""
👨‍💻 مشخصات کاربر به شرح زیر است 👇🏻:
🪄 وضعیت اکانت کاربر : <code>{'غیر فعال ❌'}</code>
🔋 موجودی کاربر : <code>{informations['Balance']} تومان</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>

--------------------------------🪬-------------------------------

♻️ به پنل مدیریت بازگشتید ♻️

🆔 @{Config['UsernameBot']}""", buttons=Buttons.CreatorPanel, parse_mode='html')
            else:
                await client.send_message(event2.sender_id, "", buttons=Buttons.CancelProcec)
        else:
            await client.send_message(event2.sender_id, f"❌ توجه کنید : لطفا فقط آیدی عددی کاربر را ارسال کنید نه چیز دیگری.\n\n🙏🏻 باتشکر.\n🆔 @{Config['UsernameBot']}", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern="📣 پیام رسانی 📣", func=admins_check))
async def send_panel_sender(event):
    await client.send_message(event.sender_id, "چه نوعی", buttons=Buttons.SenderPanel)


@client.on(NewMessage(pattern="🖇 پیام همگانی", func=admins_check))
async def send_message_to_all(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "پیامتو بده بدم به همه", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_message_for_send_all(event2):
        if event2.message.message == event.message.message:
            return False
        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_message_for_send_all)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "کنسل شد", buttons=Buttons.CreatorPanel)
        else:
            client.remove_event_handler(get_message_for_send_all)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "موفقیت امیز بود", buttons=Buttons.CreatorPanel)
            await send_to_all(event2.sender_id, event2.message, await Database.user_list())


@client.on(NewMessage(pattern="📎 فوروارد همگانی", func=admins_check))
async def forward_message_to_all(event):
    AdminResponsive.append(event.sender_id)
    await client.send_message(event.sender_id, "پیامتو بده فوروارد کنم به همه", buttons=Buttons.CancelProcec)

    @client.on(NewMessage(func=lambda e: e.is_private and e.sender_id in AdminResponsive))
    async def get_message_for_forward_all(event2):
        if event2.message.message == event.message.message:
            return False
        elif event2.message.message == "❌ کنسل کردن ❌":
            client.remove_event_handler(get_message_for_forward_all)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "کنسل شد", buttons=Buttons.CreatorPanel)
        else:
            client.remove_event_handler(get_message_for_forward_all)
            AdminResponsive.remove(event2.sender_id)
            await client.send_message(event.sender_id, "موفقیت امیز بود", buttons=Buttons.CreatorPanel)
            await forward_to_all(event2.sender_id, event2.message, await Database.user_list())


@client.on(NewMessage(pattern='🔙 برگشت 🔙', func=admins_check))
async def back(event):
    await admin_panel(event)


@client.on(NewMessage(pattern='❌ بستن پنل مدیر ❌', func=admins_check))
async def close_panel(event):
    await start_panel(event)

# ------------------------------------------------------ User pack -------------------------------------------------------------


@client.on(NewMessage(pattern='/start', func=lambda e: e.is_private and e.sender_id not in AdminResponsive))
async def start_panel(event):
    if event.sender_id in UserResponsive:UserResponsive.remove(event.sender_id)
    if str(event.sender_id) in list(ResponsivePack["get_code"].keys()):del ResponsivePack["get_code"][str(event.sender_id)]
    if str(event.sender_id) in list(ResponsivePack["get_phone_number"].keys()):del ResponsivePack["get_phone_number"][str(event.sender_id)]
    if event.sender_id in ResponsivePack["work_with_bot"]:ResponsivePack["work_with_bot"].remove(event.sender_id)
    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()):del ResponsivePack["get_informations"][str(event.sender_id)]
    await Database.add_user_to_database(event.sender_id)
    if await forced_to_join(event.sender_id):

        await client.send_message(event.sender_id, 'Hello bro', buttons= Buttons.StartMenu)


@client.on(NewMessage(pattern='🛠 ساخت ربات جدید 🛠', func= users_check))
async def create_new_bot(event):
    if await forced_to_join(event.sender_id): await client.send_message(event.sender_id, 'چه نوع رباتی براتون بسازم قربان؟', buttons=Buttons.ChoiceBot)


@client.on(NewMessage(pattern='🎖 تبچی پرو', func= users_check))
async def create_pro_tabchi(event):
    if await forced_to_join(event.sender_id):
        Price = await Database.bot_price("pro")
        if await Database.check_point(event.sender_id) >= Price["Bot"]:
            await client.send_message(event.sender_id, "لطفا شماره اکانت را وارد کنید", buttons=Buttons.CancelProcec)
            UserResponsive.append(event.sender_id)
            ResponsivePack["get_phone_number"][str(event.sender_id)] = ["pro", str(event.message.message), Price["Bot"]]
            Price = 0
        else:
            await client.send_message(event.sender_id, f"موجودی شما برای خرید ربات کافی نیست, قیمت ربات {Price['Bot']} تومان است, از بخش فروشگاه بخر", buttons=Buttons.StartMenu)


@client.on(NewMessage(pattern='🏅 تبچی معمولی', func= users_check))
async def create_normal_tabchi(event):
    if await forced_to_join(event.sender_id):
        Price = await Database.bot_price("normal")
        if await Database.check_point(event.sender_id) >= Price["Bot"]:

            await client.send_message(event.sender_id, "لطفا شماره اکانت را وارد کنید", buttons=Buttons.CancelProcec)
            UserResponsive.append(event.sender_id)
            ResponsivePack["get_phone_number"][str(event.sender_id)] = ["normal", str(event.message.message), Price["Bot"]]
            Price = 0
        else:
            await client.send_message(event.sender_id, f"موجودی شما برای خرید ربات کافی نیست, قیمت ربات {Price['Bot']} تومان است, از بخش فروشگاه بخر", buttons=Buttons.StartMenu)


@client.on(NewMessage(func=lambda e: e.is_private and str(e.sender_id) in list(ResponsivePack["get_phone_number"].keys()) and e.sender_id not in AdminResponsive and e.sender_id in UserResponsive))
async def get_phone_number(event):
    phone = await is_phone(str(event.message.message))
    if event.message.message == ResponsivePack["get_phone_number"][str(event.sender_id)][1] or event.message.message == '/start':
        return False
    elif event.message.message == "❌ کنسل کردن ❌" and event.sender_id not in GetPhoneLimit:
        try:
            remove(fr"./sessions/{phone[1]}.session")
            if phone[1] in list(clients.keys()): del clients[phone[1]]
            
        except :
            pass
        UserResponsive.remove(event.sender_id)
        del ResponsivePack["get_phone_number"][str(event.sender_id)]
        await client.send_message(event.sender_id, "ok", buttons=Buttons.StartMenu)
    elif len(phone) == 2 and phone[0] == True:
        GetPhoneLimit.append(event.sender_id)
        get_numbers = await Database.get_numbers_for_check()
        if str(event.message.message) in get_numbers:
            GetPhoneLimit.remove(event.sender_id)
            await client.send_message(event.sender_id, "این شماره در دیتابیس ما وجود دارد لطفا یک شماره دیگر ارسال کنید", buttons= Buttons.CancelProcec)
        else:
            await client.send_message(event.sender_id, 'لطفا مدتی منتظر بمانید', buttons=Buttons.CancelProcec)
            Request = await Generator(str(phone[1])).send_code_request(ResponsivePack["get_phone_number"][str(event.sender_id)][0], event.sender_id)
            if Request == True:
                
                ResponsivePack["get_code"][str(event.sender_id)] = [
                    ResponsivePack["get_phone_number"][str(event.sender_id)][0],
                    str(event.message.message),
                    ResponsivePack["get_phone_number"][str(event.sender_id)][2],
                    str(phone[1])
                ]
                
                del ResponsivePack["get_phone_number"][str(event.sender_id)]
                await client.send_message(event.sender_id, "کد ارسال شد, کد رو بده بیاد", buttons=Buttons.CancelProcec)
                GetPhoneLimit.remove(event.sender_id)

            elif len(Request) == 2 and Request[0] == "error":
                try:
                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                    remove(fr"./sessions/{phone[1]}.session")
                except :
                    pass

                await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=Buttons.StartMenu)
                del ResponsivePack["get_phone_number"][str(event.sender_id)]
                GetPhoneLimit.remove(event.sender_id)
                Admins = await Database.admin_list()
                for i in Admins:
                    try:
                        await client.send_message(PeerUser(int(i)), f"""
        ربات به مشکل خورده در بخش ارسال کد و ارور ناشناخته ای داده است

        متن ارور به شرح زیر است:

        {str(Request[1])}
        """)
                    except:
                        pass

                Admins = 0
            elif Request == "PhoneNumberInvalidError":
                GetPhoneLimit.remove(event.sender_id)
                await client.send_message(event.sender_id, "شماره ارسالی شما اشتباه است ", buttons=Buttons.CancelProcec)
            
            elif Request == "agien" :
                GetPhoneLimit.remove(event.sender_id)
                await client.send_message(event.sender_id, "مجدد تلاش کنید", buttons=Buttons.StartMenu)
                del ResponsivePack["get_phone_number"][str(event.sender_id)]
                try:
                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                    remove(fr"./sessions/{phone[1]}.session")
                except :
                    pass

            elif Request == "PhoneNumberBannedError": 
                GetPhoneLimit.remove(event.sender_id)
                await client.send_message(event.sender_id, "شماره ارسالی از تلگرام بن شده است", buttons=Buttons.CancelProcec)
                try:
                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                    remove(fr"./sessions/{phone[1]}.session")
                except :
                    pass
                

            elif Request == "PhoneNumberFloodError": 
                GetPhoneLimit.remove(event.sender_id)
                await client.send_message(event.sender_id, "شماره ارسالی شما توسط تلگرام محدود شده است", buttons=Buttons.CancelProcec)
                try:
                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                    remove(fr"./sessions/{phone[1]}.session")
                except :
                    pass
                

            elif Request == "FloodWaitError": 
                GetPhoneLimit.remove(event.sender_id)
                await client.send_message(event.sender_id, "شماره ارسالی شما توسط تلگرام محدود شده است", buttons=Buttons.CancelProcec)
                try:
                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                    remove(f"{phone[1]}.session")
                except :
                    pass
                

            else: 
                GetPhoneLimit.remove(event.sender_id)
                await client.send_message(event.sender_id, 'شماره اشتباه است', buttons=Buttons.CancelProcec)
                try:
                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                    remove(fr"./sessions/{phone[1]}.session")
                except :
                    pass
    else:
         await client.send_message(event.sender_id, 'شماره اشتباه است', buttons=Buttons.CancelProcec)                


@client.on(NewMessage(func=lambda e: e.is_private and str(e.sender_id) in list(ResponsivePack["get_code"].keys()) and e.sender_id not in AdminResponsive))
async def get_code(event):
    if event.message.message == ResponsivePack["get_code"][str(event.sender_id)][1] or event.message.message == '/start':
        return False

    elif event.message.message == "❌ کنسل کردن ❌" and event.sender_id not in GetCodeLimit:
        try:
            remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
            if str(ResponsivePack['get_code'][str(event.sender_id)][3]) in list(clients.keys()): del clients[ResponsivePack['get_code'][str(event.sender_id)][3]]
        except Exception as ex:
            print(ex)
        UserResponsive.remove(event.sender_id)
        del ResponsivePack["get_code"][str(event.sender_id)]
        await client.send_message(event.sender_id, "ok", buttons=Buttons.StartMenu)

    elif str(event.message.message).isnumeric() and len(str(event.message.message)) == 5:
        GetCodeLimit.append(event.sender_id)
        await client.send_message(event.sender_id, "مدتی صبر کنید")
        Request = await Generator(ResponsivePack["get_code"][str(event.sender_id)][3]).create_tabchi(event.message.message)
        PriceBot = ResponsivePack["get_code"][str(event.sender_id)][2]

        if Request == True:
            del ResponsivePack["get_code"][str(event.sender_id)]
            UserResponsive.remove(event.sender_id)
            await Database.del_point(event.sender_id, PriceBot)
            await client.send_message(event.sender_id, "تبریک ربات شما ساخته شد", buttons=Buttons.StartMenu)
            GetCodeLimit.remove(event.sender_id)

        elif Request == "BadCode":
            await client.send_message(event.sender_id, "کد اشتباهه دوباره بده , اگر بازم اشتباه بود ازاول تلاش کن", buttons=Buttons.CancelProcec)
            GetCodeLimit.remove(event.sender_id)
    
            
        elif Request == "NeedPassword":
            del ResponsivePack["get_code"][str(event.sender_id)]
            UserResponsive.remove(event.sender_id)
            try:
                if str(str(ResponsivePack['get_code'][str(event.sender_id)][3])) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
            except :
                pass
            await client.send_message(event.sender_id, "پسورد دو مرحله ای را پاک کنید سپس مجدد تلاش کنید", buttons=Buttons.StartMenu)
            GetCodeLimit.remove(event.sender_id)

        elif Request == "FloodWait":
            try:
                if str(str(ResponsivePack['get_code'][str(event.sender_id)][3])) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
            except :
                pass
            remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
            UserResponsive.remove(event.sender_id)
            del ResponsivePack["get_code"][str(event.sender_id)]
            
            await client.send_message(event.sender_id, "اکانت شما توسط تلگرام محدود است بعدا تلاش کنید", buttons=Buttons.StartMenu)
            GetCodeLimit.remove(event.sender_id)

        elif Request == "ClientNotFound":
            del ResponsivePack["get_code"][str(event.sender_id)]
            UserResponsive.remove(event.sender_id)
            await client.send_message(event.sender_id, "برای اکانت شما مشکلی پیش امد مجدد تلاش کنید", buttons=Buttons.StartMenu)
            GetCodeLimit.remove(event.sender_id)

        elif len(Request) == 2 and Request[0] == "error":
            try:
                if str(str(ResponsivePack['get_code'][str(event.sender_id)][3])) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
            except :
                pass
            GetCodeLimit.remove(event.sender_id)
            del ResponsivePack["get_code"][str(event.sender_id)]
            UserResponsive.remove(event.sender_id)
            await client.send_message(event.sender_id, "مشکلی پیش امد مجدد تلاش کنید", buttons=Buttons.StartMenu)
            Admins = await Database.admin_list()
            for i in Admins:
                try:
                    await client.send_message(PeerUser(int(i)), f"""
    ربات به مشکل خورده در بخش ارسال کد و ارور ناشناخته ای داده است

    متن ارور به شرح زیر است:

    {str(Request[1])}
    """)

                except:
                    pass

    else:
        await client.send_message(event.sender_id, "کد ارسالی اشتباه است", buttons=Buttons.CancelProcec)


@client.on(NewMessage(pattern='🔐 حساب کاربری', func=users_check))
async def account(event):
    if await forced_to_join(event.sender_id):
        information = await Database.all_informations(event.sender_id)
        if information != "not found":
            await client.send_message(event.sender_id, f"""
📊 - وضعیت حساب شما به شرح زیر است :
    
✍ نام شما : <code>{event.chat.first_name}</code>
🔢 ایدی عددی شما : <code>{event.sender_id}</code> 
🤑 موجودی شما : <code>{information["Balance"]} تومان</code>
🎖 تعداد تبچی های پرو شما : <code>{information["BotNum"]["Pro"]}</code>
🏅 - تعداد تبچی های معمولی شما : <code>{information["BotNum"]["Normal"]}</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>

🆔 <b>@{Config["UsernameBot"]}</b>
""", buttons=Buttons.StartMenu, parse_mode="html")
        else:
            await client.send_message(event.sender_id, "لطفا مجدد استارت کنید\n/start")


@client.on(NewMessage(pattern='🤖 ربات های من', func=users_check))
async def my_bots(event):
    if await forced_to_join(event.sender_id):
        Bots = await Database.get_bot(event.sender_id)
        if len(Bots) == 0:
            if event.sender_id in UserResponsive:
                UserResponsive.remove(event.sender_id)
            if event.sender_id in ResponsivePack["work_with_bot"]:
                ResponsivePack["work_with_bot"].remove(event.sender_id)
            await client.send_message(event.sender_id, 'شما رباتی ندارید', buttons=Buttons.StartMenu)
            return False
        if event.sender_id not in UserResponsive:
            UserResponsive.append(event.sender_id)
        if event.sender_id not in ResponsivePack["work_with_bot"]:
            ResponsivePack["work_with_bot"].append(event.sender_id)
        button = [
            [Button.inline('🛠 پنل مدیریت تبچی ها 🛠', '')],
            [Button.inline('شماره', ''), Button.inline('نوع', ''),Button.inline('⏳ اشتراک', ''), Button.inline('انتخاب', '')]
        ]
        for i in Bots:
            button.append(
                [
                    Button.inline(str(i)),
                    Button.inline(f"🔅 {str(Bots[i]['Type'])}"),
                    Button.inline(f"⏱ {str(ceil(round(int(Bots[i]['Uptime'])*24/1440/24)))} روز"),
                    Button.inline('⚙️ مدیریت', f"work-{str(i)}-{str(Bots[i]['Type'])}")
                ]
            )
        button.append(
            [
                Button.inline('❌ بستن پنل ❌', 'ClosePanel')
            ]
        )
        await sleep(1)
        await client.send_message(event.sender_id, f"""
    این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.
    این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.این یک متن تستی است برای تست خرید شما.

    @{Config["UsernameBot"]}
    """, buttons=button)


@client.on(CallbackQuery(func=lambda e: e.is_private and e.sender_id in UserResponsive and e.sender_id in ResponsivePack["work_with_bot"] and e.sender_id not in AdminResponsive))
async def work_with_bot(event: CallbackQuery.Event):
    data = str(event.data.decode())

    if data.startswith('work-'):
        data = data.replace('work-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        if data[0] not in list(ResponsivePack["send_to_admins"].keys()):
            ResponsivePack["send_to_admins"][data[0]] = False

        if  data[1].lower() == 'normal': buttons = await TabchiKeyboard(data[0], data[1]).normal_keyboard()
        elif  data[1].lower() == 'pro': buttons= await TabchiKeyboard(data[0], data[1]).pro_main_panel()
    
        await event.edit('biya koso sag kiram dahanet', buttons=buttons)

    elif data.startswith("SendToGroupeMemberPanel-"):
        data = data.replace('SendToGroupeMemberPanel-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False

        buttons = await TabchiKeyboard(data[0], data[1]).pro_send_to_group_member_panel()
        await event.edit('biya koso sag kiram dahanet', buttons=buttons)

    elif data.startswith("GroupToGropPanel-"):
        data = data.replace('GroupToGropPanel-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        buttons = await TabchiKeyboard(data[0], data[1]).pro_group_to_group_panel()
        await event.edit('biya koso sag kiram dahanet', buttons=buttons)

    elif data.startswith("SendToMemberGroupStart-"): 
        data = data.replace('SendToMemberGroupStart-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit("صبر کنید")
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(str(data[0]), event.sender_id).connect()
            groups = await Tabchi(str(data[0]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                group_name = ""
                for i in groups[1]:
                    group_name += (f"<code>{i.name}</code>, ")
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, f"به ممبرای کدوم گروه پیام بدم؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                ResponsivePack["get_informations"][str(event.sender_id)] = {
                    "part": "get_group_for_send_to_member_group",
                    "phone_number": data[0],
                    "type": data[1]
                }
                
            else:
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
                ResponsivePack["work_with_bot"].append(event.sender_id)
                TabchiLimit.remove(data[0])

        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except FloodWaitError as e:
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])

        except Exception as ex:
            print(ex)
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(data[0])
        
    elif data.startswith("ForwardToMemberGroupStart-"): 
        data = data.replace('ForwardToMemberGroupStart-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit("صبر کنید")
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(str(data[0]), event.sender_id).connect()
            groups = await Tabchi(str(data[0]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                group_name = ""
                for i in groups[1]:
                    group_name += (f"<code>{i.name}</code>, ")
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, f"به ممبرای کدوم گروه پیام بدم؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                ResponsivePack["get_informations"][str(event.sender_id)] = {
                    "part": "get_group_for_forward_to_member_group",
                    "phone_number": data[0],
                    "type": data[1]
                }
                
            else:
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
                ResponsivePack["work_with_bot"].append(event.sender_id)
                TabchiLimit.remove(data[0])

        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data, event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data)
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data)
            
        except FloodWaitError as e:
            await Tabchi(data, event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data)

        except Exception as ex:
            print(ex)
            await Tabchi(data, event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(data)

    elif data.startswith("SendToAdminStatus-"): 
        data = data.replace('SendToAdminStatus-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        try:
            if data[0] not in list(ResponsivePack["send_to_admins"]): ResponsivePack["send_to_admins"][data[0]] = False
            elif ResponsivePack["send_to_admins"][data[0]] == True: ResponsivePack["send_to_admins"][data[0]] = False
            elif ResponsivePack["send_to_admins"][data[0]] == False: ResponsivePack["send_to_admins"][data[0]] = True
            
            buttonss = await TabchiKeyboard(data[0], data[1]).pro_send_to_group_member_panel()
            print(ResponsivePack["send_to_admins"])
            await event.edit('متن تستی متن تستی متن تستی متن تستی متن تستی متن تستی متن تستی ', buttons = buttonss)
             
        except Exception as ex:
            print(ex)
    
    elif data.startswith("MemberListInGroup-"): 
        data = data.replace('MemberListInGroup-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit("صبر کنید")
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(str(data[0]), event.sender_id).connect()
            groups = await Tabchi(str(data[0]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                group_name = ""
                for i in groups[1]:
                    group_name += (f"<code>{i.name}</code>, ")
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, f"لیست ممبرای کدومو درارم برات؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                ResponsivePack["get_informations"][str(event.sender_id)] = {
                    "part": "get_group_for_members_list",
                    "phone_number": data[0],
                    "type": data[1]
                }
                
            else:
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
                ResponsivePack["work_with_bot"].append(event.sender_id)
                TabchiLimit.remove(data[0])

        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except FloodWaitError as e:
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])

        except Exception as ex:
            print(ex)
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(data[0])

    elif data.startswith("GroupToGroupStart-"): 
        data = data.replace('GroupToGroupStart-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit("صبر کنید")
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(str(data[0]), event.sender_id).connect()
            groups = await Tabchi(str(data[0]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                group_name = ""
                for i in groups[1]:
                    group_name += (f"<code>{i.name}</code>, ")
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, f"گروه مبدا کدام است؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                ResponsivePack["get_informations"][str(event.sender_id)] = {
                    "part": "get_first_group",
                    "phone_number": data[0],
                    "type": data[1],
                    "first_group" : "",
                    "second_group" : ""
                    
                }
                
            else:
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
                ResponsivePack["work_with_bot"].append(event.sender_id)
                TabchiLimit.remove(data[0])

        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except FloodWaitError as e:
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])

        except Exception as ex:
            print(ex)
            await Tabchi(data, event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(data)

    elif data.startswith("ConfigAccPanel-"):
        data = data.replace('ConfigAccPanel-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        buttons = await TabchiKeyboard(data[0], data[1]).config_acc_panel()
        await event.edit('biya koso sag kiram dahanet', buttons=buttons)

    elif data.startswith("BackToMenu-"):
        data = data.replace('BackToMenu-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        buttons = await TabchiKeyboard(data[0], data[1]).pro_main_panel() if data[1].lower() == "pro" else await TabchiKeyboard(data[0], data[1]).normal_keyboard()
        await event.edit('biya koso sag kiram dahanet', buttons=buttons)
    
    elif data == "BackToBotList":
        await event.delete()
        await my_bots(event)

    elif data == "ClosePanel":
        await event.edit('پنل بسته شد', buttons=Buttons.StartMenu)
        if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()):
            del ResponsivePack["get_informations"][str(event.sender_id)]
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        UserResponsive.remove(event.sender_id)
        
    elif data.startswith("Amar-"):
        data = data.replace('Amar-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit:
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit('لطفا منتظر بمانید')
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(data[0], event.sender_id).connect()
            pv = await Tabchi(data[0], event.sender_id).get_pv_dialogs()
            groupe = await Tabchi(data[0], event.sender_id).get_groupe_dialogs()
            await event.edit(f"""
    pv : {len(pv[1])}
    groupe: {len(groupe[1])}
    """, buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
            await Tabchi(data[0], event.sender_id).disconnect()
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, data[0])
            TabchiLimit.remove(data[0])
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])

            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await Database.delete_bot(event.sender_id, data[0])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            
        
        
        except Exception as ex:
            print(ex)
            await Tabchi(data[0], event.sender_id).disconnect()
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])        

    elif data.startswith("Informations-"):
        data = data.replace('Informations-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit('لطفا کمی صبر کنید')
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(data[0], event.sender_id).connect()
            stats = await Tabchi(data[0], event.sender_id).stats()
            await event.edit(f"""
🤵‍♂️ نام اکانت : {stats["first_name"]}

👨‍👩‍👧‍👦 نام خانوادگی : {stats["last_name"]}

🔢 ایدی عددی : {stats["user_id"]}

🆔 یوزرنیم : @{stats["username"]}

📱 شماره تلفن : +{stats["phone"]}

⏳ اشتراک : {stats["uptime"]} روز دیگر

⁉️ نوع : {stats["type"]}

@{Config["UsernameBot"]}
""",buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
            await Tabchi(data[0], event.sender_id).disconnect()
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
        
        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, data[0])
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
        
        except Exception as ex:
            print(ex)
            await Tabchi(data, event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data)

    elif data.startswith("ChangeName-"):
        data = data.replace('ChangeName-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "اسم چی بزارم", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "change_first_name",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ChangeLastName-"):
        data = data.replace('ChangeLastName-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "نام خانوادگی چی بزارم", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "change_last_name",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("SendToAll-"):
        data = data.replace('SendToAll-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "پیامت رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "send_to_all",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ForwardToAll-"):
        data = data.replace('ForwardToAll-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "پیامت رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "forward_to_all",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("AddProfile-"):
        data = data.replace('AddProfile-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "عکسو بده بیاد", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "add_profile",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ChangeBio-"):
        data = data.replace('ChangeBio-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "بیو رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "change_bio",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ChangeUserName-"):
        data = data.replace('ChangeUserName-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "یوزرنیمو بدون @ بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "change_username",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("JoinToGroup-"):
        data = data.replace('JoinToGroup-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "لینک گروهو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "join_to_groupe",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("LeftTheGroupe-"):
        data = data.replace('LeftTheGroupe-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit("صبر کنید")
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(str(data[0]), event.sender_id).connect()
            groups = await Tabchi(str(data[0]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                group_name = ""
                for i in groups[1]:
                    group_name += (f"<code>{i.name}</code>, ")
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, f"از کدوم لفت بدم؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                ResponsivePack["get_informations"][str(event.sender_id)] = {
                    "part": "left_the_groupe",
                    "phone_number": data[0],
                    "type": data[1]
                }
                
            else:
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
                ResponsivePack["work_with_bot"].append(event.sender_id)
                TabchiLimit.remove(data[0])

        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except FloodWaitError as e:
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])

        except Exception as ex:
            print(ex)
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(data[0])

    elif data.startswith("AddMemberToGroupe-"):
        data = data.replace('AddMemberToGroupe-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(str(data[0]), event.sender_id).connect()
            groups = await Tabchi(str(data[0]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                group_name = ""
                for i in groups[1]:
                    group_name += (f"<code>{i.name}</code>, ")
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, f"به کدوم گروه اد کنم؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                ResponsivePack["get_informations"][str(event.sender_id)] = {
                "part": "add_member_to_groupe",
                "phone_number": data[0],
                "type": data[1]
            }
            else:
                await Tabchi(str(data[0]), event.sender_id).disconnect()
                TabchiLimit.remove(data[0])
                await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
                ResponsivePack["work_with_bot"].append(event.sender_id)     
        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
            
        except FloodWaitError as e:
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])

        except Exception as ex:
            print(ex)
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(data[0]) 

    elif data.startswith("SendToAllPvs-"):
        data = data.replace('SendToAllPvs-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "پیامت رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "send_to_pvs",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("SendToAllGroups-"):
        data = data.replace('SendToAllGroups-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "پیامت رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "send_to_groups",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ForwardToAllPvs-"):
        data = data.replace('ForwardToAllPvs-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "پیامت رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "forward_to_pvs",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ForwardToAllGroups-"):
        data = data.replace('ForwardToAllGroups-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        message = await event.edit("اندکی صبر . . .")
        await message.delete()
        await client.send_message(event.sender_id, "پیامت رو بده", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part": "forward_to_groups",
            "phone_number": data[0],
            "type": data[1]
        }

    elif data.startswith("ClearAcc-"):
        data = data.replace('ClearAcc-', '').split("-")
        Uptime = await Database.get_bot(event.sender_id)
        if Uptime[data[0]]["Uptime"] <= 0:
            await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
            Uptime = 0
            return False
        elif data[0] in TabchiLimit: 
            await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
            return False
        try:
            TabchiLimit.append(data[0])
            await event.edit('لطفا کمی صبر کنید', buttons= Buttons.StartMenu)
            ResponsivePack["work_with_bot"].remove(event.sender_id)
            await Tabchi(data[0], event.sender_id).connect()
            ResponsivePack["work_with_bot"].append(event.sender_id)
            stats = await Tabchi(data[0], event.sender_id).clear_acc()
            await client.send_message(event.sender_id, f"ربات پاکسازی شد", buttons= [Button.inline('برگشت', f'BackToMenu-{data[0]}-{data[1]}')])
            await Tabchi(data[0], event.sender_id).disconnect()
            TabchiLimit.remove(data[0])
        
        except AuthKeyUnregisteredError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, data[0])
            TabchiLimit.remove(data[0])
            
        except UserDeactivatedBanError:
            await Tabchi(data[0], event.sender_id).disconnect()
            remove(fr'./sessions/{data[0]}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, data[0])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
        
        except FloodError as e:
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} ثانیه توسط تلگرام محدود شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
        
        except Exception as ex:
            print(ex)
            await Tabchi(data[0], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(data[0])
        

@client.on(NewMessage(func=lambda e: e.is_private and e.sender_id not in ResponsivePack["work_with_bot"] and e.sender_id in UserResponsive and e.sender_id not in AdminResponsive and str(e.sender_id) in list(ResponsivePack["get_informations"].keys())))
async def get_informations(event: custom.message.Message):
    if event.message.message == '/start':
        return False
    
    check = ResponsivePack["get_informations"][str(event.sender_id)]
    
    if event.message.message == '❌ کنسل کردن ❌': # cancel procec
        if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
        if check["phone_number"] in TabchiLimit: TabchiLimit.remove(check["phone_number"])
        if "phone_number" in list(ResponsivePack["get_informations"][str(event.sender_id)].keys()):
            message = await client.send_message(event.sender_id, 'لطفا صبر کنید', buttons= Buttons.StartMenu)
            await sleep(0.5)
            await client.send_message(event.sender_id ,'عملیات کنسل شد', buttons= [Button.inline('برگشت', f"BackToMenu-{check['phone_number']}-{check['type']}")])
        elif "type" in list(ResponsivePack["get_informations"][str(event.sender_id)].keys()) and "phone_number" not in list(ResponsivePack["get_informations"][str(event.sender_id)].keys()):
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            await client.send_message(event.sender_id, 'بازگشتید', buttons= Buttons.BuyTabchi)
    
    elif check["part"] == "get_num_bot": # get number for buy bot
        del ResponsivePack["get_informations"][str(event.sender_id)]
        if str(event.message.message).isnumeric():
            if int(event.message.message) <= 0:
                ResponsivePack["get_informations"][str(event.sender_id)] = check
                await client.send_message(event.sender_id, 'فقط مقدار مثبت و غیر صفر', buttons= Buttons.CancelProcec)
            else:
                getPricec = await Database.bot_price(check["type"])
                Price = int(getPricec["Bot"]) * int(event.message.message)
                send = await client.send_message(event.sender_id, 'درحال ساخت فاکتور لطفا صبر کنید', buttons= Button.clear())
                await sleep(0.5)
                creat_hash = await Hashing.encoder(event.sender_id, Price)
                pay_button = [
                    [Button.url(f'🏧 پرداخت {Price} هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={creat_hash}')],
                    [Button.inline('🔙 برگشت به قبل', 'BackToBuyBotMenu')]
                ]
                await send.delete()
                await client.send_message(event.sender_id, f'فاکتور شما مبلغ : {Price} تومان است', buttons= pay_button)
                await client.send_message(event.sender_id, '☝️ فاکتور شما اماده شد از دکمه پرداخت اقدام به پرداخت هزینه کنید', buttons= Buttons.StartMenu)
                UserResponsive.remove(event.sender_id)
        else:
            await client.send_message(event.sender_id, 'فقط عدد ارسال کنید نه چیز دیگری', buttons= Buttons.CancelProcec)
            ResponsivePack["get_informations"][str(event.sender_id)] = check
    
    elif check["part"] == "get_custom_cash": # get number for add balance
        del ResponsivePack["get_informations"][str(event.sender_id)]
        if str(event.message.message).isnumeric():
            if int(event.message.message) <= 0:
                ResponsivePack["get_informations"][str(event.sender_id)] = check
                await client.send_message(event.sender_id, 'فقط مقدار مثبت و غیر صفر', buttons= Buttons.CancelProcec)
            else:
                send = await client.send_message(event.sender_id, 'درحال ساخت فاکتور لطفا صبر کنید', buttons= Button.clear())
                creat_hash = await Hashing.encoder(event.sender_id, str(event.message.message))
                pay_button = [
                    [Button.url(f'لینک پرداخت', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}/GenLink?ID={creat_hash}')],
                    [Button.inline('🔙 برگشت به قبل', 'BackToBuyBotMenu')]
                ]
                await send.delete()
                await client.send_message(event.sender_id, f'لینک پرداخت شما اماده است, کلیک کنید\n\nمبلغ : {event.message.message} تومان', buttons= pay_button)
                await client.send_message(event.sender_id, '☝️ فاکتور شما اماده شد از دکمه پرداخت اقدام به پرداخت هزینه کنید', buttons= Buttons.StartMenu)
                UserResponsive.remove(event.sender_id)
        else:
            await client.send_message(event.sender_id, 'فقط عدد ارسال کنید نه چیز دیگری', buttons= Buttons.CancelProcec)
            ResponsivePack["get_informations"][str(event.sender_id)] = check
    
    elif check["part"] == 'change_first_name':  # change first name
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            
            if connect == True:
                change_req = await Tabchi(check["phone_number"], event.sender_id).change_first_name(str(event.message.message))
                if change_req == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])
                
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

        except Exception as ex:
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

    elif check["part"] == 'change_last_name':  # change last name
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            
            if connect == True:
                change_req = await Tabchi(check["phone_number"], event.sender_id).change_last_name(str(event.message.message))
                if change_req == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])

                
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

        except Exception as ex:
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

    elif check["part"] == 'change_bio':  # change bio
        if len(str(event.message.message)) > 70:
            await client.send_message(event.sender_id, f'تعداد کاراکتر ها باید نهایتا 70 تا باشه, تعداد کاراکتر های پیام شما {len(event.message.message)} عدد است', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            return False
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            
            if connect == True:
                change_req = await Tabchi(check["phone_number"], event.sender_id).change_biography(str(event.message.message))
                
                if change_req == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

        except Exception as ex:
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
   
    elif check["part"] == 'change_username':  # change username
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            
            if connect == True:
                change_req = await Tabchi(check["phone_number"], event.sender_id).change_username(str(event.message.message))
                
                if change_req == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
        
        except UsernameOccupiedError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('یوزرنیم ارسالی شما وجود دارد, لطفا یک یوزرنیم دیگر انتخاب کنید', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])
            

        except UsernameInvalidError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('یوزرنیم ارسالی شما اشتباه است , فقط باید شامل [a-z] و اعداد  باشد', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])

        except Exception as ex:
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            TabchiLimit.remove(check["phone_number"])

    elif check["part"] == 'add_profile':  # change profile
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید')
            if event.media.photo:
                photo = await client.download_media(event.media.photo, f'./Pictures/{check["phone_number"]}.png')
                connect = await Tabchi(check["phone_number"], event.sender_id).connect()
                if connect == True:
                    change_req = await Tabchi(check["phone_number"], event.sender_id).change_profile(photo)
                    if change_req == True:
                        await Tabchi(check["phone_number"], event.sender_id).disconnect()
                        await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                        remove(f'./Pictures/{check["phone_number"]}.png')
                        ResponsivePack["work_with_bot"].append(event.sender_id)
                        TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            remove(fr'./Pictures/{check["phone_number"]}.png')
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            remove(fr'./Pictures/{check["phone_number"]}.png')
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
        
        except AttributeError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(f'./Pictures/{check["phone_number"]}.png')
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('فقط و فقط عکس ارسال کنید با فرمت JPG یا PNG', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])
        
        except AlbumPhotosTooManyError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(f'./Pictures/{check["phone_number"]}.png')
            await message.edit('تعداد آلبوم عکس ها زیاد است', buttons= Buttons.CancelProcec)
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            TabchiLimit.remove(check["phone_number"])
        
        except FilePartsInvalidError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(f'./Pictures/{check["phone_number"]}.png')
            await message.edit('عکس ارسالی ایراد دارد لطفا عکس دیگری را ارسال کنید', buttons= Buttons.CancelProcec)
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            TabchiLimit.remove(check["phone_number"])
        
        except ImageProcessFailedError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(f'./Pictures/{check["phone_number"]}.png')
            await message.edit('اپلود عکس با مشکل مواجه شد دوست عزیز, لطفا عکس کم حجم تری را ارسال کنید که سریع اپلود بشه', buttons= Buttons.CancelProcec)
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            TabchiLimit.remove(check["phone_number"])

        except PhotoCropSizeSmallError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(f'./Pictures/{check["phone_number"]}.png')
            await message.edit('سایز عکس ارسالی بسیار کوچک است لطفا عکس دیگری را ارسال کنید', buttons= Buttons.CancelProcec)
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            TabchiLimit.remove(check["phone_number"])

        except PhotoExtInvalidError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(f'./Pictures/{check["phone_number"]}.png')
            await message.edit('فرمت ارسالی عکس اشتباه است, یا باید JPG باشد یا PNG', buttons= Buttons.CancelProcec)
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            TabchiLimit.remove(check["phone_number"])

        except Exception as ex:
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            try:
                remove(f'./Pictures/{check["phone_number"]}.png')
            except:
                pass
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            print(ex)

    elif check["part"] == 'send_to_all':  # send to all
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                Pvs = await Tabchi(check["phone_number"], event.sender_id).get_pv_dialogs()
                Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
                All = Pvs[1] + Group[1]
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).send(
                    list= All,
                    message= event.message,
                )
                if change_req["status"] == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(event.sender_id, f"""
عملیات ارسال به همه با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های ارسال شده : {change_req["Sended"]}
👎 تعداد پیام های ارسال نشده : {change_req["Error"]}
""", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
                    
                
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
    elif check["part"] == 'send_to_pvs':  # send to pvs
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                Pvs = await Tabchi(check["phone_number"], event.sender_id).get_pv_dialogs()
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).send(
                    list= Pvs[1],
                    message= event.message,
                )
                if change_req["status"] == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(event.sender_id, f"""
عملیات ارسال به پیوی ها ها با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های ارسال شده : {change_req["Sended"]}
👎 تعداد پیام های ارسال نشده : {change_req["Error"]}
""", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
    
    elif check["part"] == 'send_to_groups':  # send to groups
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).send(
                    list= Group[1],
                    message= event.message,
                )
                if change_req["status"] == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(event.sender_id, f"""
عملیات ارسال به گروه ها با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های ارسال شده : {change_req["Sended"]}
👎 تعداد پیام های ارسال نشده : {change_req["Error"]}
""", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
   
    elif check["part"] == 'forward_to_all':  # forward to all
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                
                Pvs = await Tabchi(check["phone_number"], event.sender_id).get_pv_dialogs()
                Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
                All = Pvs[1] + Group[1]
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).forward(
                    list= All,
                    message= event.message,
                )
                if change_req["status"] == True:
                    
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(event.sender_id, f"""
عملیات فوروارد به همه با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های فوروارد شده : {change_req["Sended"]}
👎 تعداد پیام های فوروارد نشده : {change_req["Error"]}
""", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
    
    elif check["part"] == 'forward_to_pvs':  # forward to pvs
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                Pvs = await Tabchi(check["phone_number"], event.sender_id).get_pv_dialogs()
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).forward(
                    list= Pvs[1],
                    message= event.message,
                )
                if change_req["status"] == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(event.sender_id, f"""
عملیات فوروارد به پیوی ها با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های فوروراد شده : {change_req["Sended"]}
👎 تعداد پیام های فوروراد نشده : {change_req["Error"]}
""", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
   
    elif check["part"] == 'forward_to_groups':  # forward to groups
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).forward(
                    list= Group[1],
                    message= event.message,
                )
                if change_req["status"] == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(event.sender_id, f"""
عملیات فوروراد به گروه ها با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های فوروراد شده : {change_req["Sended"]}
👎 تعداد پیام های فوروراد نشده : {change_req["Error"]}
""", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            print(ex)
    
    elif check["part"] == 'join_to_groupe':  # join to group
        try:
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            link = str(event.message.message)
            if link.startswith('https://t.me/+'): link = link.replace('https://t.me/+', '')
            elif link.startswith('http://t.me/+'): link = link.replace('http://t.me/+', '')
            elif link.startswith('https://telegram.me/+'): link = link.replace('https://telegram.me/+', '')
            elif link.startswith('http://telegram.me/+'): link = link.replace('http://telegram.me/+', '')
            elif link.startswith('t.me/+'): link = link.replace('t.me/+', '')
            elif link.startswith('telegram.me'): link = link.replace('telegram.me', '')
            
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            
            if connect == True:
                join_req = await Tabchi(check["phone_number"], event.sender_id).join_to_groupe(link)
                
                if join_req == True:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await message.edit(f'عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')], parse_mode= 'html')
                    ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])

        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
        
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
        
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await message.edit(f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except ChannelsTooMuchError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('ربات توی گروه های زیادی عضو است دیگر نمیتواند عضو شود', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])
        
        except InviteHashExpiredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('لینک ارسالی اشتباه است لطفا دقت کنید دوست عزیز', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])
        
        except UsersTooMuchError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('تعداد ممبر های این گروه به حداکثر رسیده, نمیتوان جوین شد', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])
        
        except UserAlreadyParticipantError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            if str(event.sender_id) not in list(ResponsivePack["get_informations"].keys()): ResponsivePack["get_informations"][str(event.sender_id)] = check
            await message.edit('ربات درحال حاضر در این گروه جوین است', buttons= Buttons.CancelProcec)
            TabchiLimit.remove(check["phone_number"])
        
        
        except Exception as ex:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            print(ex)
   
    elif check["part"] == 'left_the_groupe':  # left the group
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
            
            if connect == True:
                
                if Group[1] == []:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])
                    await message.edit('ربات عضو هیچ گروهی نیست', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    return
                else:
                    
                    for i in Group[1]:
                        if str(event.message.message) == str(i.name):
                            
                            change_req = await Tabchi(check["phone_number"], event.sender_id).left_the_groupe(str(i.name))
                            
                            if change_req == True:
                                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                                await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                                ResponsivePack["work_with_bot"].append(event.sender_id)
                                TabchiLimit.remove(check["phone_number"])
                                return True
                                
                            else:
                                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                                await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                                ResponsivePack["get_informations"][str(event.sender_id)] = check
                                TabchiLimit.remove(check["phone_number"])
                                
                    else:
                        await Tabchi(check["phone_number"], event.sender_id).disconnect()
                        await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                        ResponsivePack["get_informations"][str(event.sender_id)] = check
                        TabchiLimit.remove(check["phone_number"])
                    
                
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await message.edit(f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

        except Exception as ex:
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
            
    elif check["part"] == 'add_member_to_groupe':  # add user to group
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
            
            if connect == True:
                
                if Group[1] == []:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await message.edit('ربات عضو هیچ گروهی نیست, پس نمیتواند کسی را به گروهی اضافه کند', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    TabchiLimit.remove(check["phone_number"])
                    return
                
                else:
                    for i in Group[1]:
                        if str(event.message.message) == str(i.name):
                            change_req = await Tabchi(check["phone_number"], event.sender_id).add_user_to_group(i)
                            if change_req == True:
                                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                                if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                                await message.edit('عملیات با موفقیت انجام شد برادر', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                                TabchiLimit.remove(check["phone_number"])
                                return True

                    else:
                        await Tabchi(check["phone_number"], event.sender_id).disconnect()
                        if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                        await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                        TabchiLimit.remove(check["phone_number"])
                    
                
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])

        except BotsTooMuchError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChannelInvalidError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChannelPrivateError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChatAdminRequiredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChatInvalidError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except UsersTooMuchError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except Exception as ex:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
            print(ex)
    
    elif check["part"] == "get_group_for_members_list": # get users in group
        try:
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            Group = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
            
            if connect == True:
                
                if Group[1] == []:
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    TabchiLimit.remove(check["phone_number"])
                    await message.edit('ربات عضو هیچ گروهی نیست', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    return
                else:
                    
                    for i in Group[1]:
                        if str(event.message.message) == str(i.name):
                            
                            req = await Tabchi(check["phone_number"], event.sender_id).get_users_in_group(i)
                            
                            if len(req) != 0:
                                users_first_name = ""
                                
                                for i in req: users_first_name += f"{i.first_name} , "
                                    
                                    
                                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                                await message.edit(f'عملیات موفقیت امیز بود, لیست ممبرا های فعال به شرح زیر است\n\n {users_first_name}\n\nتعداد ممبر های گروه : {len(req)}', buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                                if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()): del ResponsivePack["get_informations"][str(event.sender_id)]
                                if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                                TabchiLimit.remove(check["phone_number"])
                                return True
                                
                            else:
                                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                                await message.edit('گروه ممبر ندارد, یک گروه دیگر را بگید', buttons= Buttons.CancelProcec)
                                ResponsivePack["get_informations"][str(event.sender_id)] = check
                                TabchiLimit.remove(check["phone_number"])
                                return False
                                
                    else:
                        await Tabchi(check["phone_number"], event.sender_id).disconnect()
                        await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                        ResponsivePack["get_informations"][str(event.sender_id)] = check
                        TabchiLimit.remove(check["phone_number"])
                        return False
                    
                
            
        except AuthKeyUnregisteredError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except UserDeactivatedBanError:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await message.edit('متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except FloodWaitError as e:
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await message.edit(f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False

        except Exception as ex:
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await event.edit('مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
       
    elif check["part"] == "get_group_for_send_to_member_group": # send message to members in group || inja
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            await Tabchi(check["phone_number"], event.sender_id).connect()
            wait_message = await client.send_message(event.sender_id, "صبر کنید")
            groups = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                
                for i in groups[1]:
                    
                    if str(event.message.message) == str(i.name):
                        await Tabchi(check["phone_number"], event.sender_id).disconnect()
                        check["group"] = i
                        check["part"] = "get_message_for_send_to_member_group"
                        ResponsivePack["get_informations"][str(event.sender_id)] = check
                        await wait_message.delete()
                        await client.send_message(event.sender_id, 'پیامتو بده', buttons= Buttons.CancelProcec)
                        TabchiLimit.remove(check["phone_number"])
                        return True
                                  
                else:
                    
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await wait_message.delete()
                    await  client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                    ResponsivePack["get_informations"][str(event.sender_id)] = check
                    TabchiLimit.remove(check["phone_number"])
                    return False
                
            else:
                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                await client.send_message(event.sender_id, "ربات درون گروهی ک شما گفتین عضو نیست", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                TabchiLimit.remove(check["phone_number"])
                return False
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False

        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
    
    elif check["part"] == "get_group_for_forward_to_member_group": # forward message to members in group || inja
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            await Tabchi(check["phone_number"], event.sender_id).connect()
            wait_message = await client.send_message(event.sender_id, "صبر کنید")
            groups = await Tabchi(check["phone_number"], event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                
                for i in groups[1]:
                    
                    if str(event.message.message) == str(i.name):
                        await Tabchi(check["phone_number"], event.sender_id).disconnect()
                        check["group"] = i
                        check["part"] = "get_message_for_forward_to_member_group"
                        ResponsivePack["get_informations"][str(event.sender_id)] = check
                        await wait_message.delete()
                        await client.send_message(event.sender_id, 'پیامتو بده', buttons= Buttons.CancelProcec)
                        TabchiLimit.remove(check["phone_number"])
                        return True
                                  
                else:
                    
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await wait_message.delete()
                    await  client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                    ResponsivePack["get_informations"][str(event.sender_id)] = check
                    TabchiLimit.remove(check["phone_number"])
                    return False
                
            else:
                await Tabchi(check["phone_number"], event.sender_id).disconnect()
                if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                await client.send_message(event.sender_id, "ربات درون گروهی ک شما گفتین عضو نیست", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                TabchiLimit.remove(check["phone_number"])
                return False
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False

        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
    
    elif check["part"] == "get_message_for_send_to_member_group": # daryaft payam baraye ersal be pv member haye group
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).pro_send(
                    group= check["group"],
                    message= event.message,
                    send_to_admin= ResponsivePack["send_to_admins"][check["phone_number"]]
                )
                if change_req["status"] == True:
                    
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(
                        event.sender_id,
                        f"""
عملیات ارسال به اعضای گروه {check["group"].name} با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های ارسال شده : {change_req["Sended"]}
👎 تعداد پیام های ارسال نشده : {change_req["Error"]}
""", 
                    buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
    
    elif check["part"] == "get_message_for_forward_to_member_group": # daryaft payam baraye forward be pv member haye group
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            message = await client.send_message(event.sender_id, 'صبر کنید . . .')
            connect = await Tabchi(check["phone_number"], event.sender_id).connect()
            if connect == True:
                
                await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= Buttons.StartMenu)
                change_req = await Tabchi(check["phone_number"], event.sender_id).pro_forward(
                    group= check["group"],
                    message= event.message,
                    send_to_admin= ResponsivePack["send_to_admins"][check["phone_number"]]
                )
                if change_req["status"] == True:
                    
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                    if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                    await client.send_message(
                        event.sender_id,
                        f"""
عملیات فوروارد به اعضای گروه {check["group"].name} با موفقیت انجام شد ✅
📱 شماره : {check["phone_number"]}
👍 تعداد پیام های فوروارد شده : {change_req["Sended"]}
👎 تعداد پیام های فوروارد نشده : {change_req["Error"]}
""", 
                    buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                    
                    TabchiLimit.remove(check["phone_number"])
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            await Database.delete_bot(event.sender_id, check["phone_number"])
            TabchiLimit.remove(check["phone_number"])
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            
        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
        
    elif check["part"] == "get_first_group": # get first group for group to group
       
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            
            wait_message = await client.send_message(event.sender_id, "صبر کنید")
            await Tabchi(str(check["phone_number"]), event.sender_id).connect()
            groups = await Tabchi(str(check["phone_number"]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                
                group_name = ""
                for i in groups[1]:
                    
                    if str(event.message.message) == str(i.name):
                        
                        for ii in groups[1]:
                            if str(ii.name) != str(event.message.message):group_name += (f"<code>{ii.name}</code> , ")
                            
                            
                        if group_name != "":
                            
                            await Tabchi(str(check["phone_number"]), event.sender_id).disconnect()
                            check["first_group"] = i
                            check["part"] = "get_second_group"
                            ResponsivePack["get_informations"][str(event.sender_id)] = check
                            TabchiLimit.remove(check["phone_number"])
                            await wait_message.delete()
                            await client.send_message(event.sender_id, f"گروه مقصد کدام است؟\n\n\n\n{group_name}", buttons= Buttons.CancelProcec, parse_mode= 'html')
                            return True
                                
                        else:
                            
                            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                            await Tabchi(str(check["phone_number"]), event.sender_id).disconnect()
                            await client.send_message("ربات درون گروه دیگری عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                            TabchiLimit.remove(check["phone_number"])
                            return False
                        
                        
                    
                    
                                
                else:
                    
                    group_name = ""
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await wait_message.delete()
                    await client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                    ResponsivePack["get_informations"][str(event.sender_id)] = check
                    TabchiLimit.remove(check["phone_number"])
                    return False
                    

                
            else:
                
                if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                await Tabchi(str(check["phone_number"]), event.sender_id).disconnect()
                await client.send_message("ربات درون گروه دیگری عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                TabchiLimit.remove(check["phone_number"])
                return False
            
            
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False

        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
    
    elif check["part"] == "get_second_group": #  get first group for group to group
        try:
            
            del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.append(check["phone_number"])
            
            wait_message = await client.send_message(event.sender_id, "صبر کنید")
            await Tabchi(str(check["phone_number"]), event.sender_id).connect()
            groups = await Tabchi(str(check["phone_number"]), event.sender_id).get_groupe_dialogs()
            if groups[1] != []:
                
                for i in groups[1]:
                    if str(event.message.message) == str(check["first_group"].name):
                        
                        await Tabchi(str(check["phone_number"]), event.sender_id).disconnect()
                        await wait_message.delete()
                        await client.send_message(event.sender_id, "این گروه , یه گروه دیگه بگو کصخل", buttons= Buttons.CancelProcec)
                        ResponsivePack["get_informations"][str(event.sender_id)] = check
                        TabchiLimit.remove(check["phone_number"])
                    
                    elif str(event.message.message) == str(i.name):
                        
                        check["second_group"] = i 
                        
                        await wait_message.delete()
                        Users = await Tabchi(check["phone_number"], event.sender_id).get_users_in_group(check["first_group"])
                        req = await Tabchi(check["phone_number"], event.sender_id).group_to_group(check["first_group"], check["second_group"])
                        
                        await client.send_message(event.sender_id, f"""
ادد شده : {req["Add"]}
ادد نشده که نشد ادد شن : {req["Error"]}

""",
buttons= [Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                        
                        if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                        if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                        TabchiLimit.remove(check["phone_number"])
                        await Tabchi(str(check["phone_number"]), event.sender_id).disconnect()
                        return True
                        
                    
                                
                else:
                    
                    await wait_message.delete()
                    await Tabchi(check["phone_number"], event.sender_id).disconnect()
                    await client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= Buttons.CancelProcec)
                    ResponsivePack["get_informations"][str(event.sender_id)] = check
                    TabchiLimit.remove(check["phone_number"])
                    return False
                    

                
            else:
                
                if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
                if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
                await Tabchi(str(check["phone_number"]), event.sender_id).disconnect()
                await client.send_message("ربات درون گروه دیگری عضو نیست قربان", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
                TabchiLimit.remove(check["phone_number"])
                return False
            
            
            
        except AuthKeyUnregisteredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except UserDeactivatedBanError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            remove(fr"./sessions/{check['phone_number']}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=[Button.inline('برگشت', f'BackToBotList')])
            await Database.delete_bot(event.sender_id, check["phone_number"])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
            
        except FloodWaitError as e:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False

        except BotsTooMuchError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChannelInvalidError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChannelPrivateError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChatAdminRequiredError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except ChatInvalidError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except UsersTooMuchError:
            
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, "", buttons=[Button.inline('برگشت', f'BackToMenu-{check["phone_number"]}-{check["type"]}')])
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            TabchiLimit.remove(check["phone_number"])
        
        except Exception as ex:
            
            print(ex)
            await Tabchi(check["phone_number"], event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=[Button.inline('برگشت', f'BackToBotList')])
            if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()) :del ResponsivePack["get_informations"][str(event.sender_id)]
            if event.sender_id not in ResponsivePack["work_with_bot"]: ResponsivePack["work_with_bot"].append(event.sender_id)
            TabchiLimit.remove(check["phone_number"])
            return False
    
    
# support
@client.on(NewMessage(pattern='☎️ پشتیبانی', func=users_check))
async def supporter(event):
    if await forced_to_join(event.sender_id):
        await client.send_message(event.sender_id, """
    بزن رو این بری پیش پشتیبان کصخل سگ
    """, buttons=[Button.url('پشتیبان', 'http://t.me/sir_sardar')])


# rahnamaye robot
@client.on(NewMessage(pattern='📑 راهنما', func=users_check))
async def help(event):
    if await forced_to_join(event.sender_id):
        await client.send_message(event.sender_id, 'متن راهنما', buttons=Buttons.StartMenu)


# ghavanin robot
@client.on(NewMessage(pattern='⚖️ قوانین', func=users_check))
async def rules(event):
    if await forced_to_join(event.sender_id):
        await client.send_message(event.sender_id, 'متن قوانین', buttons=Buttons.StartMenu)


# Bot shomare majazi
@client.on(NewMessage(pattern= '🛒 خرید اکانت', func= users_check))
async def buy_account(event):
    if await forced_to_join(event.sender_id):
        await client.send_message(event.sender_id, 'از ربات خودمون بخر', buttons=[Button.url('خرید اکانت مجازی', f'https://t.me/{Config["UsernameBotShomareMajazi"]}')])


#shop
@client.on(NewMessage(pattern= '🛍 فروشگاه', func= users_check))
async def shop(event):
    if await forced_to_join(event.sender_id):
        await client.send_message(event.sender_id, 'به فروشگاه خوش امدید', buttons= Buttons.ShopItem)


@client.on(CallbackQuery(func= users_check))
async def shop_menu(event):
    data = str(event.data.decode())
    
    if data == "BuyBot": await event.edit('به بخش خرید ربات خوش امدید انتخاب کنید', buttons= Buttons.BuyBotMenu)

    elif data == "SharjPanel":await event.edit('به بخش شارژ خوش امدید, انتخاب کنید', buttons= await Buttons.SharjMenu(event.sender_id))
    
    elif data == "CustomSharj":
        await event.edit("چقدر میخوای شارژ کنی (به تومان بگو)؟", buttons= Buttons.CancelProcec)
        UserResponsive.append(event.sender_id)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part" : "get_custom_cash"
        }
    
    elif data == "ExtensionBot": await event.edit('به بخش تمدید اشترام خوش امدید', buttons= Buttons.ExtensionMenu)
        
    elif data == "BackToShopItem": await event.edit('به بخش اول بازگشتید', buttons= Buttons.ShopItem)
    
    elif data == "BackToBuyBotMenu": await event.edit('به بخش خرید بازگشتید', buttons= Buttons.BuyBotMenu)
    
    elif data == "BuyTabchi": await event.edit('به بخش خرید تبچی خوش امدید', buttons= Buttons.BuyTabchi)
    
    elif data == "ExtensionTabchi":
        but = await Buttons.tabchis_list(event.sender_id)
        if but[0] == True: await event.edit('به بخش تمدید تبچی خوش امدید', buttons= but[1])
            
        elif but[0] == False: await event.edit('شما تبچی ندارید', buttons= but[1])
    
    elif data == "BackToExtensionMenu": await event.edit('به بخش تمدید ربات برگشتید', buttons= Buttons.ExtensionMenu)
    
    elif data == "BackToTabchiList": await event.edit('به بخش لیست تبچی هایتان برگشتید', buttons= await Buttons.tabchis_list(event.sender_id))
    
    elif data == "BuyProTabchi":
        await event.edit("چنتا میخوای؟", buttons= Buttons.CancelProcec)
        UserResponsive.append(event.sender_id)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part" : "get_num_bot",
            "type" : "pro"
        }
    
    elif data == "BuyNormalTabchi":
        UserResponsive.append(event.sender_id)
        await event.edit("چنتا میخوای؟", buttons= Buttons.CancelProcec)
        ResponsivePack["get_informations"][str(event.sender_id)] = {
            "part" : "get_num_bot",
            "type" : "normal"
        }

    
    elif data.startswith("SelectTabchiForExtension-"):
        data = data.replace("SelectTabchiForExtension-", "").split("-")
        await event.edit('چقدر شارژ شه؟', buttons= await Buttons.tabchi_extension(data[0], data[1]))
    
    elif data.startswith("Extension-"):
        data = data.replace("Extension-", "").split("-")
        balance = await Database.all_informations(event.sender_id)
        balance = balance["Balance"]
        price = await Database.bot_price(data[2])
        price = price[data[0]]
        if balance >= price:
            await Database.add_uptime(event.sender_id, data[1], int(data[0]) * 1440)
            await Database.del_point(event.sender_id, price)
            await event.edit(f'تمدید با موفقیت انجام شد, ربات تبچی با شماره {data[1]} به مدت {data[0]} روز شارژ شد')
        else:
            event.edit('موجودی کافی نیست ابتداموجودی خود را افزایش دهید', buttons= Buttons.ShopItem)


# back to main menu
@client.on(NewMessage(pattern='◀️ برگشت', func=users_check))
async def back_to_home(event):
    if await forced_to_join(event.sender_id):
        await client.send_message(event.sender_id, 'به منو بازگشتید', buttons=Buttons.StartMenu)


@aiocron.crontab("*/1 * * * *")
async def deduct_tabchi_uptime():
    try:
        uptimes = await Database.deduct_uptime()
        for i in uptimes:
            
            if uptimes[i] != {}:
                
                for ii in uptimes[i]:
                    
                    for iii in uptimes[i][ii]:

                        if i == "24H":
                            await client.send_message(PeerUser(int(ii)), f'کاربر گرامی ربات تبچی شما با شماره <code>{iii}</code> فقط 24 ساعت دیگر اشتراک دارد',parse_mode= 'html')
                            
                        elif i == "12H":
                            await client.send_message(PeerUser(int(ii)), f'کاربر گرامی ربات تبچی شما با شماره <code>{iii}</code> فقط 12 ساعت دیگر اشتراک دارد',parse_mode= 'html')
                            
                        elif i == "6H":
                            await client.send_message(PeerUser(int(ii)), f'کاربر گرامی ربات تبچی شما با شماره <code>{iii}</code> فقط 6 ساعت دیگر اشتراک دارد',parse_mode= 'html')
                            
                        elif i == "3H":
                            await client.send_message(PeerUser(int(ii)), f'کاربر گرامی ربات تبچی شما با شماره <code>{iii}</code> فقط 3 ساعت دیگر اشتراک دارد',parse_mode= 'html')
                            
                        elif i == "End":
                            await client.send_message(PeerUser(int(ii)), f'کاربر گرامی اشتراک ربات تبچی شما با شماره <code>{iii}</code> به پایان رسید',parse_mode= 'html')
    except Exception as ex:
        print(ex)



# ------------------------------------------------------------------ tabchi config -------------------------------------------------------------

if "__main__" == __name__:

    print('Bot is online :)')
    client.run_until_disconnected()