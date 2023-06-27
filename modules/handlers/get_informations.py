from modules.handlers.step import Step, Limit
from telethon.errors import *
from telethon.tl.functions.channels import GetFullChannelRequest
from telethon.types import PeerUser, PeerChannel
from os import remove, path, unlink
from time import time
from uuid import uuid4
import jdatetime

from config import BotConfig
from modules.tools.sender import send_to_all
from modules.enums.enums import SendOrForward
from modules.database import Database
from modules.app import client
from modules.source.tabchi_pro_manual import Tabchi
from modules.resiver.login import Generator
from modules.buttons import (
    BotTextButton,
    InlineTabchiButton, 
    BotInlineButton
)
from modules.errors.resiver import (
    ClientAlreadyExists,
    ClientNotFound,
    BadCode,
    ShortCode
)


def delete_step(user_id, phone):

    if (str(phone) in Limit.Limit): del Limit.Limit[str(user_id)]
    if (phone in Limit.tabchi_limit): Limit.tabchi_limit.remove(phone)

class GetInformations:


    @staticmethod
    async def from_user(event):

        if event.message.message == '/start':
            return
        
        check = Limit.Limit[str(event.sender_id)]
        part, phone_number, type = check["part"], phone_number, check["typr"]

        
        if event.message.message == '❌ کنسل کردن ❌': # cancel procec
            
            if phone_number in Limit.tabchi_limit: Limit.tabchi_limit(phone_number)

            del Limit.Limit[str(event.sender_id)]
            message = await client.send_message(event.sender_id, 'لطفا صبر کنید', buttons=BotTextButton.start_menu)
            await client.send_message(event.sender_id ,'عملیات کنسل شد', buttons=InlineTabchiButton().back_to_menu)
        
            
            return
        
        try:

            match (part):
            
                # case "get_num_bot": # get number for buy bot

                    
                #     if str(event.message.message).isnumeric():
                #         if int(event.message.message) <= 0:
                #             Limit.Limit[str(event.sender_id)] = check
                #             await client.send_message(event.sender_id, 'فقط مقدار مثبت و غیر صفر', buttons= BotTextButton.cancel_procec)
                #         else:
                #             getPricec = await Database.bot_price(type)
                #             Price = int(getPricec["Bot"]) * int(event.message.message)
                #             send = await client.send_message(event.sender_id, 'درحال ساخت فاکتور لطفا صبر کنید', buttons= Button.clear())
                #             await sleep(0.5)
                #             creat_hash = await Hashing.encoder(event.sender_id, Price)
                #             pay_button = [
                #                 [Button.url(f'🏧 پرداخت {Price} هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={creat_hash}')],
                #                 [Button.inline('🔙 برگشت به قبل', 'BackToBuyBotMenu')]
                #             ]
                #             await send.delete()
                #             await client.send_message(event.sender_id, f'فاکتور شما مبلغ : {Price} تومان است', buttons= pay_button)
                #             await client.send_message(event.sender_id, '☝️ فاکتور شما اماده شد از دکمه پرداخت اقدام به پرداخت هزینه کنید', buttons= BotTextButton.start_menu)
                            
                #     else:
                #         await client.send_message(event.sender_id, 'فقط عدد ارسال کنید نه چیز دیگری', buttons= BotTextButton.cancel_procec)
                #         Limit.Limit[str(event.sender_id)] = check
                
                # case "get_custom_cash": # get number for add balance
                    
                #     if str(event.message.message).isnumeric():
                #         if int(event.message.message) <= 0:
                #             Limit.Limit[str(event.sender_id)] = check
                #             await client.send_message(event.sender_id, 'فقط مقدار مثبت و غیر صفر', buttons= BotTextButton.cancel_procec)
                #         else:
                #             send = await client.send_message(event.sender_id, 'درحال ساخت فاکتور لطفا صبر کنید', buttons= Button.clear())
                #             creat_hash = await Hashing.encoder(event.sender_id, str(event.message.message))
                #             pay_button = [
                #                 [Button.url(f'لینک پرداخت', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={creat_hash}')],
                #                 [Button.inline('🔙 برگشت به قبل', 'BackToBuyBotMenu')]
                #             ]
                #             await send.delete()
                #             await client.send_message(event.sender_id, f'لینک پرداخت شما اماده است, کلیک کنید\n\nمبلغ : {event.message.message} تومان', buttons= pay_button)
                #             await client.send_message(event.sender_id, '☝️ فاکتور شما اماده شد از دکمه پرداخت اقدام به پرداخت هزینه کنید', buttons= BotTextButton.start_menu)
                            
                #     else:
                #         await client.send_message(event.sender_id, 'فقط عدد ارسال کنید نه چیز دیگری', buttons= BotTextButton.cancel_procec)
                #         Limit.Limit[str(event.sender_id)] = check
                


                case ("GET-PHONE"):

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
                            await client.send_message(event.sender_id, "این شماره در دیتابیس ما وجود دارد لطفا یک شماره دیگر ارسال کنید", buttons= BotTextButton.cancel_procec)
                        else:
                            await client.send_message(event.sender_id, 'لطفا مدتی منتظر بمانید', buttons=BotTextButton.cancel_procec)
                            Request = await Generator(str(phone[1])).send_code_request(ResponsivePack["get_phone_number"][str(event.sender_id)][0], event.sender_id)
                            if Request == True:
                                
                                ResponsivePack["get_code"][str(event.sender_id)] = [
                                    ResponsivePack["get_phone_number"][str(event.sender_id)][0],
                                    str(event.message.message),
                                    ResponsivePack["get_phone_number"][str(event.sender_id)][2],
                                    str(phone[1])
                                ]
                                
                                del ResponsivePack["get_phone_number"][str(event.sender_id)]
                                await client.send_message(event.sender_id, "کد ارسال شد, کد رو بده بیاد", buttons=BotTextButton.cancel_procec)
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
                                await client.send_message(event.sender_id, "شماره ارسالی شما اشتباه است ", buttons=BotTextButton.cancel_procec)
                            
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
                                await client.send_message(event.sender_id, "شماره ارسالی از تلگرام بن شده است", buttons=BotTextButton.cancel_procec)
                                try:
                                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                                    remove(fr"./sessions/{phone[1]}.session")
                                except :
                                    pass
                                

                            elif Request == "PhoneNumberFloodError": 
                                GetPhoneLimit.remove(event.sender_id)
                                await client.send_message(event.sender_id, "شماره ارسالی شما توسط تلگرام محدود شده است", buttons=BotTextButton.cancel_procec)
                                try:
                                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                                    remove(fr"./sessions/{phone[1]}.session")
                                except :
                                    pass
                                

                            elif Request == "FloodWaitError": 
                                GetPhoneLimit.remove(event.sender_id)
                                await client.send_message(event.sender_id, "شماره ارسالی شما توسط تلگرام محدود شده است", buttons=BotTextButton.cancel_procec)
                                try:
                                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                                    remove(f"{phone[1]}.session")
                                except :
                                    pass
                                

                            else: 
                                GetPhoneLimit.remove(event.sender_id)
                                await client.send_message(event.sender_id, 'شماره اشتباه است', buttons=BotTextButton.cancel_procec)
                                try:
                                    if str(phone[1]) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                                    remove(fr"./sessions/{phone[1]}.session")
                                except :
                                    pass
                    else:
                        await client.send_message(event.sender_id, 'شماره اشتباه است', buttons=BotTextButton.cancel_procec)     




                # case ("GET-CODE"):

                #     if str(event.message.message).isnumeric() and len(str(event.message.message)) == 5:

                #         GetCodeLimit.append(event.sender_id)
                #         await client.send_message(event.sender_id, "مدتی صبر کنید")
                #         Request = await Generator(ResponsivePack["get_code"][str(event.sender_id)][3]).create_tabchi(event.message.message)
                #         PriceBot = ResponsivePack["get_code"][str(event.sender_id)][2]

                #         if Request == True:
                #             del ResponsivePack["get_code"][str(event.sender_id)]
                #             UserResponsive.remove(event.sender_id)
                #             await Database.del_point(event.sender_id, PriceBot)
                #             await client.send_message(event.sender_id, "تبریک ربات شما ساخته شد", buttons=Buttons.StartMenu)
                #             GetCodeLimit.remove(event.sender_id)

                #         elif Request == "BadCode":
                #             await client.send_message(event.sender_id, "کد اشتباهه دوباره بده , اگر بازم اشتباه بود ازاول تلاش کن", buttons=BotTextButton.cancel_procec)
                #             GetCodeLimit.remove(event.sender_id)
                    
                            
                #         elif Request == "NeedPassword":
                #             del ResponsivePack["get_code"][str(event.sender_id)]
                #             UserResponsive.remove(event.sender_id)
                #             try:
                #                 if str(str(ResponsivePack['get_code'][str(event.sender_id)][3])) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                #                 remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
                #             except :
                #                 pass
                #             await client.send_message(event.sender_id, "پسورد دو مرحله ای را پاک کنید سپس مجدد تلاش کنید", buttons=Buttons.StartMenu)
                #             GetCodeLimit.remove(event.sender_id)

                #         elif Request == "FloodWait":
                #             try:
                #                 if str(str(ResponsivePack['get_code'][str(event.sender_id)][3])) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                #                 remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
                #             except :
                #                 pass
                #             remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
                #             UserResponsive.remove(event.sender_id)
                #             del ResponsivePack["get_code"][str(event.sender_id)]
                            
                #             await client.send_message(event.sender_id, "اکانت شما توسط تلگرام محدود است بعدا تلاش کنید", buttons=Buttons.StartMenu)
                #             GetCodeLimit.remove(event.sender_id)

                #         elif Request == "ClientNotFound":
                #             del ResponsivePack["get_code"][str(event.sender_id)]
                #             UserResponsive.remove(event.sender_id)
                #             await client.send_message(event.sender_id, "برای اکانت شما مشکلی پیش امد مجدد تلاش کنید", buttons=Buttons.StartMenu)
                #             GetCodeLimit.remove(event.sender_id)

                #         elif len(Request) == 2 and Request[0] == "error":
                #             try:
                #                 if str(str(ResponsivePack['get_code'][str(event.sender_id)][3])) in list(clients.keys()): del clients[str(ResponsivePack['get_code'][str(event.sender_id)])]
                #                 remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
                #             except :
                #                 pass
                #             GetCodeLimit.remove(event.sender_id)
                #             del ResponsivePack["get_code"][str(event.sender_id)]
                #             UserResponsive.remove(event.sender_id)
                #             await client.send_message(event.sender_id, "مشکلی پیش امد مجدد تلاش کنید", buttons=Buttons.StartMenu)
                #             Admins = await Database.admin_list()
                #             for i in Admins:
                #                 try:
                #                     await client.send_message(PeerUser(int(i)), f"""
                #     ربات به مشکل خورده در بخش ارسال کد و ارور ناشناخته ای داده است

                #     متن ارور به شرح زیر است:

                #     {str(Request[1])}
                #     """)

                #                 except:
                #                     pass

                #     else:
                #         await client.send_message(event.sender_id, "کد ارسالی اشتباه است", buttons=BotTextButton.cancel_procec)



















                case (Step.CHANGE_FIRST_NAME):  # change first name

                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()
                    
                    if (connect):

                        change_req = await Tabchi(phone_number, event.sender_id).change_first_name(str(event.message.message))

                        if (change_req):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                            delete_step(event.sender_id, phone_number)
                        
                case (Step.CHANGE_LAST_NAME):  # change last name

                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()
                    
                    if (connect):

                        change_req = await Tabchi(phone_number, event.sender_id).change_last_name(str(event.message.message))

                        if (change_req):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                            delete_step(event.sender_id, phone_number)
                            
                case (Step.CHANGE_BIO):  # change bio

                    if (len(str(event.message.message))) > 70:

                        await client.send_message(event.sender_id, f'تعداد کاراکتر ها باید نهایتا 70 تا باشه, تعداد کاراکتر های پیام شما {len(event.message.message)} عدد است', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        return
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()
                    
                    if (connect):

                        change_req = await Tabchi(phone_number, event.sender_id).change_biography(str(event.message.message))
                        
                        if (change_req):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                            delete_step(event.sender_id, phone_number)
        
                case (Step.CHANGE_USERNAME):  # change username

                    try:
                        
                        Limit.tabchi_limit.add(phone_number)
                        message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                        connect = await Tabchi(phone_number, event.sender_id).connect()
                        
                        if (connect):

                            change_req = await Tabchi(phone_number, event.sender_id).change_username(str(event.message.message))
                            
                            if (change_req):

                                await Tabchi(phone_number, event.sender_id).disconnect()
                                await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                delete_step(event.sender_id, phone_number)

                    except UsernameOccupiedError:

                        await Tabchi(phone_number, event.sender_id).disconnect()
                        await message.edit('یوزرنیم ارسالی شما وجود دارد, لطفا یک یوزرنیم دیگر انتخاب کنید', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)

                    except UsernameInvalidError:

                        await Tabchi(phone_number, event.sender_id).disconnect()
                        await message.edit('یوزرنیم ارسالی شما اشتباه است , فقط باید شامل [a-z] و اعداد  باشد', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)

                case (Step.CHANGE_PROFILE):  # change profile

                    try:
                        
                        Limit.tabchi_limit.add(phone_number)
                        message = await client.send_message(event.sender_id, 'صبر کنید')

                        if (event.media.photo):

                            photo = await client.download_media(event.media.photo, f'./Pictures/{phone_number}.png')
                            connect = await Tabchi(phone_number, event.sender_id).connect()

                            if (connect):

                                change_req = await Tabchi(phone_number, event.sender_id).change_profile(photo)

                                if (change_req):

                                    await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                    delete_step(event.sender_id, phone_number)
                    
                    except AttributeError:
                        await message.edit('فقط و فقط عکس ارسال کنید با فرمت JPG یا PNG', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except AlbumPhotosTooManyError:
                        await message.edit('تعداد آلبوم عکس ها زیاد است', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except FilePartsInvalidError:
                        await message.edit('عکس ارسالی ایراد دارد لطفا عکس دیگری را ارسال کنید', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ImageProcessFailedError:
                        await message.edit('اپلود عکس با مشکل مواجه شد دوست عزیز, لطفا عکس کم حجم تری را ارسال کنید که سریع اپلود بشه', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)

                    except PhotoCropSizeSmallError:
                        await message.edit('سایز عکس ارسالی بسیار کوچک است لطفا عکس دیگری را ارسال کنید', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)

                    except PhotoExtInvalidError:
                        await message.edit('فرمت ارسالی عکس اشتباه است, یا باید JPG باشد یا PNG', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)

                    finally:
                        try: await Tabchi(phone_number, event.sender_id).disconnect()
                        except: pass
                        try:remove(f'./Pictures/{phone_number}.png')
                        except:pass

                case (Step.SEND_TO_ALL):  # send to all
                        
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):

                        Pvs = await Tabchi(phone_number, event.sender_id).get_pv_dialogs()
                        Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                        All = Pvs[1] + Group[1]
                        
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)

                        change_req = await Tabchi(phone_number, event.sender_id).send(
                            list= All,
                            message= event.message,
                        )

                        if (change_req["status"]):
                            await Tabchi(phone_number, event.sender_id).disconnect()
                            
                            
                            await client.send_message(event.sender_id, (
                                f"عملیات ارسال به همه با موفقیت انجام شد ✅\n"
                                f"📱 شماره : {phone_number}\n"
                                f"👍 تعداد پیام های ارسال شده : {change_req["Sended"]}\n"
                                f"👎 تعداد پیام های ارسال نشده : {change_req["Error"]}\n"
                                ),
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu
                            )

                            delete_step(event.sender_id, phone_number)
                        
                case (Step.SEND_TO_PVS):  # send to pvs
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):

                        Pvs = await Tabchi(phone_number, event.sender_id).get_pv_dialogs()
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)
                        change_req = await Tabchi(phone_number, event.sender_id).send(
                            list= Pvs[1],
                            message= event.message,
                        )

                        if (change_req["status"]):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await client.send_message(event.sender_id, ( 
                                f"عملیات ارسال به پیوی ها ها با موفقیت انجام شد ✅\n"
                                f"📱 شماره : {phone_number}\n"
                                f"👍 تعداد پیام های ارسال شده : {change_req["Sended"]}\n"
                                f"👎 تعداد پیام های ارسال نشده : {change_req["Error"]}\n"
                                ),
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu
                            )

                            delete_step(event.sender_id, phone_number)
                                 
                case (Step.SEND_TO_GROUPS):  # send to groups
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):

                        Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                        
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons=BotTextButton.start_menu)
                        change_req = await Tabchi(phone_number, event.sender_id).send(
                            list= Group[1],
                            message= event.message,
                        )

                        if (change_req["status"]):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await client.send_message(event.sender_id, (
                                f"عملیات ارسال به گروه ها با موفقیت انجام شد ✅\n"
                                f"📱 شماره : {phone_number}\n"
                                f"👍 تعداد پیام های ارسال شده : {change_req["Sended"]}\n"
                                f"👎 تعداد پیام های ارسال نشده : {change_req["Error"]}\n"
                                ), 
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu
                            )

                            delete_step(event.sender_id, phone_number)
                        
                case (Step.FORWARD_TO_ALL):  # forward to all
                        
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):
                        
                        Pvs = await Tabchi(phone_number, event.sender_id).get_pv_dialogs()
                        Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                        All = Pvs[1] + Group[1]
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)
                        change_req = await Tabchi(phone_number, event.sender_id).forward(
                            list= All,
                            message= event.message,
                        )

                        if (change_req["status"]):
                            
                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await client.send_message(event.sender_id, (
                                f"عملیات فوروارد به همه با موفقیت انجام شد ✅\n"
                                f"📱 شماره : {phone_number}\n"
                                f"👍 تعداد پیام های فوروارد شده : {change_req["Sended"]}\n"
                                f"👎 تعداد پیام های فوروارد نشده : {change_req["Error"]}\n"
                                ),
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu
                            )

                            delete_step(event.sender_id, phone_number)
                                    
                case (Step.FORWARD_TO_PVS):  # forward to pvs
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):

                        Pvs = await Tabchi(phone_number, event.sender_id).get_pv_dialogs()
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)
                        change_req = await Tabchi(phone_number, event.sender_id).forward(
                            list= Pvs[1],
                            message= event.message,
                        )

                        if (change_req["status"]):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await client.send_message(event.sender_id, (
                                f"عملیات فوروارد به پیوی ها با موفقیت انجام شد ✅\n"
                                f"📱 شماره : {phone_number}\n"
                                f"👍 تعداد پیام های فوروراد شده : {change_req["Sended"]}\n"
                                f"👎 تعداد پیام های فوروراد نشده : {change_req["Error"]}\n"
                                ),
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu
                            )

                            delete_step(event.sender_id, phone_number)
            
                case (Step.FORWARD_TO_GROUPS):  # forward to groups
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):

                        Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                        
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)
                        change_req = await Tabchi(phone_number, event.sender_id).forward(
                            list= Group[1],
                            message= event.message,
                        )

                        if (change_req["status"]):

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await client.send_message(event.sender_id, (
                                f"عملیات فوروراد به گروه ها با موفقیت انجام شد ✅\n"
                                f"📱 شماره : {phone_number}\n"
                                f"👍 تعداد پیام های فوروراد شده : {change_req["Sended"]}\n"
                                f"👎 تعداد پیام های فوروراد نشده : {change_req["Error"]}\n"
                                ), 
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu
                            )

                            delete_step(event.sender_id, phone_number)
                
                case (Step.JOIN_TO_GROUP):  # join to group

                    try:

                        message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                        Limit.tabchi_limit.add(phone_number)
                        link = str(event.message.message)
                        if link.startswith('https://t.me/+'): link = link.replace('https://t.me/+', '')
                        elif link.startswith('http://t.me/+'): link = link.replace('http://t.me/+', '')
                        elif link.startswith('https://telegram.me/+'): link = link.replace('https://telegram.me/+', '')
                        elif link.startswith('http://telegram.me/+'): link = link.replace('http://telegram.me/+', '')
                        elif link.startswith('t.me/+'): link = link.replace('t.me/+', '')
                        elif link.startswith('telegram.me'): link = link.replace('telegram.me', '')
                        
                        connect = await Tabchi(phone_number, event.sender_id).connect()
                        
                        if (connect):

                            join_req = await Tabchi(phone_number, event.sender_id).join_to_groupe(link)
                            
                            if (join_req):
                                
                                await message.edit(f'عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu, parse_mode= 'html')
                                delete_step(event.sender_id, phone_number)
                        
                    except ChannelsTooMuchError:

                        await message.edit('ربات توی گروه های زیادی عضو است دیگر نمیتواند عضو شود', buttons= BotTextButton.start_menu)
                        delete_step(event.sender_id, phone_number)
                    
                    except InviteHashExpiredError:

                        await message.edit('لینک ارسالی اشتباه است لطفا دقت کنید دوست عزیز', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except UsersTooMuchError:

                        await message.edit('تعداد ممبر های این گروه به حداکثر رسیده, نمیتوان جوین شد', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except UserAlreadyParticipantError:

                        await message.edit('ربات درحال حاضر در این گروه جوین است', buttons= BotTextButton.cancel_procec)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    finally:

                        await Tabchi(phone_number, event.sender_id).disconnect()
            
                case (Step.LEFT_THE_GROUP):  # left the group
                    
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()
                    Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                    
                    if (connect):
                        
                        if Group[1] == []:

                            await Tabchi(phone_number, event.sender_id).disconnect()
                            Limit.tabchi_limit.remove(phone_number)
                            await message.edit('ربات عضو هیچ گروهی نیست', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                            return
                        
                        else:
                            
                            for i in Group[1]:

                                if str(event.message.message) == str(i.name):
                                    
                                    change_req = await Tabchi(phone_number, event.sender_id).left_the_groupe(str(i.name))
                                    
                                    if (change_req):
                                        
                                        await Tabchi(phone_number, event.sender_id).disconnect()
                                        await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                        delete_step(event.sender_id, phone_number)
                                        
                                    else:

                                        await Tabchi(phone_number, event.sender_id).disconnect()
                                        await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                                        Limit.tabchi_limit.remove(phone_number)
                                        
                            else:

                                await Tabchi(phone_number, event.sender_id).disconnect()
                                await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                                Limit.tabchi_limit.remove(phone_number)
                        
                case (Step.ADD_MEMBER_TO_GROUPE):  # add user to group

                    try:
                        
                        Limit.tabchi_limit.add(phone_number)
                        message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                        connect = await Tabchi(phone_number, event.sender_id).connect()
                        Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                        
                        if (connect):
                            
                            if Group[1] == []:

                                await message.edit('ربات عضو هیچ گروهی نیست, پس نمیتواند کسی را به گروهی اضافه کند', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                Limit.tabchi_limit.remove(phone_number)
                            
                            else:

                                for i in Group[1]:

                                    if str(event.message.message) == str(i.name):

                                        change_req = await Tabchi(phone_number, event.sender_id).add_user_to_group(i)

                                        if (change_req):

                                            await message.edit('عملیات با موفقیت انجام شد ', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                            delete_step(event.sender_id, phone_number)

                                else:

                                    await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                                    Limit.tabchi_limit.remove(phone_number)

                    except BotsTooMuchError:

                        await client.send_message(event.sender_id, "خطای ربات ها خیلی زیاد است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChannelInvalidError:

                        await client.send_message(event.sender_id, "گروه اشتباه است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChannelPrivateError:

                        await client.send_message(event.sender_id, "من در گروه نیستم یا نمیشود در گروه ممبر اضافه کرد", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChatAdminRequiredError:

                        await client.send_message(event.sender_id, "در این گروه جز ادمین ها نمیتوان ممبر اد کرد", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChatInvalidError:

                        await client.send_message(event.sender_id, "گروه اشتباه است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except UsersTooMuchError:

                        await client.send_message(event.sender_id, "تعداد ممبر های گروه زیاد است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    finally:

                        await Tabchi(phone_number, event.sender_id).disconnect()
   
                case (Step.GET_GROUP_FOR_MEMBERS_LIST): # get users in group
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()
                    Group = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()
                    
                    if (connect):
                        
                        if Group[1] == []:

                            await Tabchi(phone_number, event.sender_id).disconnect()    
                            Limit.tabchi_limit.remove(phone_number)
                            await message.edit('ربات عضو هیچ گروهی نیست', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        
                        else:
                            
                            for i in Group[1]:

                                if str(event.message.message) == str(i.name):
                                    
                                    req = await Tabchi(phone_number, event.sender_id).get_users_in_group(i)
                                    
                                    if (len(req)):

                                        users_first_name = ""

                                        for i in req: users_first_name += f"{i.first_name} , "

                                        await Tabchi(phone_number, event.sender_id).disconnect()
                                        await message.edit(f'عملیات موفقیت امیز بود, لیست ممبرا های فعال به شرح زیر است\n\n {users_first_name}\n\nتعداد ممبر های گروه : {len(req)}', buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                        delete_step(event.sender_id, phone_number)
                                        
                                    else:

                                        await Tabchi(phone_number, event.sender_id).disconnect()
                                        await message.edit('گروه ممبر ندارد, یک گروه دیگر را بگید', buttons= BotTextButton.cancel_procec)
                                        Limit.tabchi_limit.remove(phone_number)
                                        
                            else:

                                await Tabchi(phone_number, event.sender_id).disconnect()
                                await message.edit('ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                                Limit.tabchi_limit.remove(phone_number)
                
                case (Step.MULTI_ACCOUNT): # send message to members in group || inja 

                    Limit.tabchi_limit.add(phone_number)
                    check["multi"] = True if event.raw_text.strip() == "بله" else False
                    check["part"] = Step.GET_MESSAGE_FOR_SEND_TO_MEMBER_GROUP
                    Limit.Limit[str(event.sender_id)] = check
                    await event.reply('پیامتو بده',buttons= BotTextButton.cancel_procec)
                    Limit.tabchi_limit.remove(phone_number)
                    
                case (Step.GET_GROUP_FOR_SEND_TO_MEMBERS_IN_GROUP): # send message to members in group || inja 
                        
                    Limit.tabchi_limit.add(phone_number)
                    Limit.tabchi_limit.remove(phone_number)
                    await Tabchi(phone_number, event.sender_id).connect()
                    wait_message = await client.send_message(event.chat_id, "صبر کنید")
                    groups = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()

                    if groups[1] != []:
                        
                        for i in groups[1]:
                            
                            if str(event.message.message) == str(i.name):

                                await Tabchi(phone_number, event.sender_id).disconnect()
                                check["group"] = i
                                check["part"] = Step.MULTI_ACCOUNT
                                Limit.Limit[str(event.sender_id)] = check
                                await wait_message.delete()
                                await event.reply("آیا میخواهید به صورت مولتی اکانت ارسال شود؟",buttons=[Button.text("بله",resize=True,single_use=True),Button.text("خیر",resize=True,single_use=True)])
                                Limit.tabchi_limit.remove(phone_number)
                                        
                        else:
                            
                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await wait_message.delete()
                            await client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                            Limit.Limit[str(event.sender_id)] = check
                            Limit.tabchi_limit.remove(phone_number)
                        
                    else:

                        await Tabchi(phone_number, event.sender_id).disconnect()
                        await client.send_message(event.sender_id, "ربات درون گروهی ک شما گفتین عضو نیست", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                
                case (Step.GET_GROUP_FOR_FORWARD_TO_MEMBERS_IN_GROUP): # forward message to members in group || inja
                                         
                    Limit.tabchi_limit.add(phone_number)
                    await Tabchi(phone_number, event.sender_id).connect()
                    wait_message = await client.send_message(event.sender_id, "صبر کنید")
                    groups = await Tabchi(phone_number, event.sender_id).get_groupe_dialogs()

                    if groups[1] != []:
                        
                        for i in groups[1]:
                            
                            if str(event.message.message) == str(i.name):

                                await Tabchi(phone_number, event.sender_id).disconnect()
                                check["group"] = i
                                check["part"] = Step.GET_MESSAGE_FOR_FORWARD_TO_MEMBER_GROUP
                                Limit.Limit[str(event.sender_id)] = check
                                await wait_message.delete()
                                await client.send_message(event.sender_id, 'پیامتو بده', buttons= BotTextButton.cancel_procec)
                                Limit.tabchi_limit.remove(phone_number)
                                        
                        else:
                            
                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await wait_message.delete()
                            await  client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                            Limit.Limit[str(event.sender_id)] = check
                            Limit.tabchi_limit.remove(phone_number)
                        
                    else:
                        await Tabchi(phone_number, event.sender_id).disconnect()
                        await client.send_message(event.sender_id, "ربات درون گروهی ک شما گفتین عضو نیست", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                        return
                
                case (Step.GET_MESSAGE_FOR_SEND_TO_MEMBER_GROUP): # daryaft payam baraye ersal be pv member haye group
                    
                    try:
                                   
                        Limit.tabchi_limit.add(phone_number)
                        order_uuid = str(int(time())) + str(uuid4()).replace("-","")[:5]
                        sent = []
                        fname = f"{order_uuid}.on"
                        message = await client.send_message(event.sender_id, 'صبر کنید . . .',buttons=[Button.inline(f"کنسل کردن سفارش",data=f"cancel_order|{fname}")])
                        connect = await Tabchi(phone_number, event.sender_id).connect()

                        if (connect):

                            await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)
                            bots = await Database.get_bot(event.sender_id)
                            open(fname, "w").write(".")
                            sended = 0
                            errors = 0
                            change_req = await Tabchi(phone_number, event.sender_id).pro_send(
                                group= check["group"],
                                message= event.message,
                                send_to_admin=Limit.send_to_admin[str(phone_number)],
                                uuid=fname
                            )

                            leached_user = change_req['users']

                            if (change_req["status"]):
                                await Tabchi(phone_number, event.sender_id).disconnect()

                            sent += change_req['sent']
                            sended += len(change_req['sent'])
                            errors += change_req['Error']

                            if (len(bots.keys()) > 1 and check['multi']):

                                for tab in bots.keys():

                                    if (tab == phone_number):
                                        continue

                                    Limit.tabchi_limit.add(tab)
                                    connect = await Tabchi(tab, event.sender_id).connect()

                                    if (connect):

                                        change_req = await Tabchi(tab, event.sender_id).pro_send(
                                            group= check["group"],
                                            message= event.message,
                                            send_to_admin=Limit.send_to_admin[str(phone_number)],
                                            uuid=fname,
                                            already_sent=sent,
                                            users=leached_user,
                                            ft=False
                                        )

                                        sended += len(change_req['sent'])
                                        sent += change_req['sent']
                                        errors += change_req['Error']

                                        if (change_req["status"]):

                                            Limit.tabchi_limit.remove(tab)
                                            await Tabchi(tab, event.sender_id).disconnect()

                                await client.send_message(
                                    event.sender_id,
                                    (
                                        f"عملیات ارسال به اعضای گروه {check["group"].name} با موفقیت انجام شد ✅\n"
                                        f"📱 شماره : {phone_number}\n"
                                        f"👍 تعداد پیام های ارسال شده : {sended}\n"
                                        f"👎 تعداد پیام های ارسال نشده : {errors}\n"
                                    ), 
                                    buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                
                                delete_step(event.sender_id, phone_number)
                        
                    except Exception as ex:
                        
                        raise ex
                    
                    finally:

                        if path.exists(fname):
                            print("deleted")
                            unlink(fname)
                
                case (Step.GET_MESSAGE_FOR_FORWARD_TO_MEMBER_GROUP): # daryaft payam baraye forward be pv member haye group
                        
                    
                    Limit.tabchi_limit.add(phone_number)
                    message = await client.send_message(event.sender_id, 'صبر کنید . . .')
                    connect = await Tabchi(phone_number, event.sender_id).connect()

                    if (connect):
                        
                        await client.send_message(event.sender_id, 'تا پایان عملیات صبر کنید', buttons= BotTextButton.start_menu)
                        change_req = await Tabchi(phone_number, event.sender_id).pro_forward(
                            group= check["group"],
                            message= event.message,
                            send_to_admin=Limit.send_to_admin[str(phone_number)]
                        )
                        if (change_req["status"]):
                            
                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await client.send_message(
                                event.sender_id,
                                (
                                    f"عملیات فوروارد به اعضای گروه {check["group"].name} با موفقیت انجام شد ✅\n"
                                    f"📱 شماره : {phone_number}\n"
                                    f"👍 تعداد پیام های فوروارد شده : {change_req["Sended"]}\n"
                                    f"👎 تعداد پیام های فوروارد نشده : {change_req["Error"]}\n"
                                ), 
                                buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                            
                            delete_step(event.sender_id, phone_number)
                    
                case (Step.GET_FIRST_GROUP): # get first group for group to group
                
                    Limit.tabchi_limit.add(phone_number)    
                    wait_message = await client.send_message(event.sender_id, "صبر کنید")
                    await Tabchi(str(phone_number), event.sender_id).connect()
                    groups = await Tabchi(str(phone_number), event.sender_id).get_groupe_dialogs()

                    if groups[1] != []:
                        
                        group_name = ""

                        for i in groups[1]:
                            
                            if str(event.message.message) == str(i.name):
                                
                                for ii in groups[1]:

                                    if str(ii.name) != str(event.message.message):group_name += (f"<code>{ii.name}</code> , ")
                                    
                                    
                                if group_name != "":
                                    
                                    await Tabchi(str(phone_number), event.sender_id).disconnect()
                                    check["first_group"] = i
                                    check["part"] = "get_second_group"
                                    Limit.Limit[str(event.sender_id)] = check
                                    Limit.tabchi_limit.remove(phone_number)
                                    await wait_message.delete()
                                    await client.send_message(event.sender_id, f"گروه مقصد کدام است؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                                        
                                else:
                                    
                                    await Tabchi(str(phone_number), event.sender_id).disconnect()
                                    await client.send_message("ربات درون گروه دیگری عضو نیست قربان", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                                    Limit.tabchi_limit.remove(phone_number)
                                        
                        else:
                            
                            await Tabchi(phone_number, event.sender_id).disconnect()
                            await wait_message.delete()
                            await client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                            Limit.tabchi_limit.remove(phone_number)                            
                        
                    else:
                        
                        await Tabchi(str(phone_number), event.sender_id).disconnect()
                        await client.send_message("ربات درون گروه دیگری عضو نیست قربان", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        delete_step(event.sender_id, phone_number)
                
                case (Step.GET_SECOND_GROUP): #  get first group for group to group
                    
                    try:
                        
                        Limit.tabchi_limit.add(phone_number)
                        wait_message = await client.send_message(event.sender_id, "صبر کنید")
                        await Tabchi(str(phone_number), event.sender_id).connect()
                        groups = await Tabchi(str(phone_number), event.sender_id).get_groupe_dialogs()
                        if groups[1] != []:
                            
                            for i in groups[1]:

                                if str(event.message.message) == str(check["first_group"].name):
                                    
                                    await wait_message.delete()
                                    await client.send_message(event.sender_id, "این گروه , یه گروه دیگه بگو کصخل", buttons= BotTextButton.cancel_procec)
                                    Limit.Limit[str(event.sender_id)] = check
                                    Limit.tabchi_limit.remove(phone_number)
                                
                                elif str(event.message.message) == str(i.name):
                                    
                                    check["second_group"] = i 
                                    await wait_message.delete()
                                    Users = await Tabchi(phone_number, event.sender_id).get_users_in_group(check["first_group"])
                                    req = await Tabchi(phone_number, event.sender_id).group_to_group(check["first_group"], check["second_group"])
                                    
                                    await client.send_message(
                                        event.sender_id,
                                        (
                                            f"ادد شده : {req["Add"]}\n"
                                            f"ادد نشده که نشد ادد شن : {req["Error"]}\n"
                                        ),
                                        buttons= InlineTabchiButton(phone_number, type).back_to_menu
                                    )

                                    delete_step(event.sender_id, phone_number)
                                            
                            else:
                                
                                await wait_message.delete()
                                await client.send_message(event.sender_id, 'ربات در گروهی با این نام جوین نیست, لطفا دقت کنید', buttons= BotTextButton.cancel_procec)
                                Limit.Limit[str(event.sender_id)] = check
                                Limit.tabchi_limit.remove(phone_number)
                                
                        else:
                            
                            await Tabchi(str(phone_number), event.sender_id).disconnect()
                            await client.send_message("ربات درون گروه دیگری عضو نیست قربان", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                            Limit.tabchi_limit.remove(phone_number)

                    except BotsTooMuchError:

                        await client.send_message(event.sender_id, "خطای ربات ها خیلی زیاد است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChannelInvalidError:

                        await client.send_message(event.sender_id, "گروه اشتباه است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChannelPrivateError:

                        await client.send_message(event.sender_id, "من در گروه نیستم یا نمیشود در گروه ممبر اضافه کرد", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChatAdminRequiredError:

                        await client.send_message(event.sender_id, "در این گروه جز ادمین ها نمیتوان ممبر اد کرد", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except ChatInvalidError:

                        await client.send_message(event.sender_id, "گروه اشتباه است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    except UsersTooMuchError:

                        await client.send_message(event.sender_id, "تعداد ممبر های گروه زیاد است", buttons=InlineTabchiButton(phone_number, type).back_to_menu)
                        Limit.tabchi_limit.remove(phone_number)
                    
                    finally:

                        await Tabchi(phone_number, event.sender_id).disconnect()

        except AuthKeyUnregisteredError:

            await Tabchi(phone_number, event.sender_id).disconnect()
            remove(fr"./sessions/{phone_number}.session")
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=InlineTabchiButton(phone_number, event.sender_id).back_to_bot_list)
            await Database.delete_bot(event.sender_id, phone_number)
            Limit.tabchi_limit.remove(phone_number)
            
        except UserDeactivatedBanError:

            await Tabchi(phone_number, event.sender_id).disconnect()
            remove(fr"./sessions/{phone_number}.session")
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=InlineTabchiButton(phone_number, event.sender_id).back_to_bot_list)
            await Database.delete_bot(event.sender_id, phone_number)
            Limit.tabchi_limit.remove(phone_number)
            
        except FloodWaitError as e:

            await Tabchi(phone_number, event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=InlineTabchiButton(phone_number, event.sender_id).back_to_bot_list)
            Limit.tabchi_limit.remove(phone_number)
            
        except Exception as ex:

            await Tabchi(phone_number, event.sender_id).disconnect()
            await client.send_message(event.sender_id, 'مشکلی پیش امد , مجدد تلاش کنید', buttons=InlineTabchiButton(phone_number, event.sender_id).back_to_bot_list)
            Limit.tabchi_limit.remove(phone_number)

    @staticmethod
    async def from_admin(event):

        part = Limit.Limit[str(event.sender_id)]["part"]

        match (part):

            case (Step.ADD_CHANNEL):

                if event.fwd_from:
                    try:
                        Channels = await Database.channel_list()
                        if int(event.fwd_from.from_id.channel_id) not in Channels:
                            Link = await client(GetFullChannelRequest(PeerChannel(int(event.fwd_from.from_id.channel_id))))

                            if Link.full_chat.admins_count != None:
                                await Database.add_channel(int(event.fwd_from.from_id.channel_id))
                                del Limit.Limit[str(event.sender_id)]
                                await client.send_message(event.sender_id, f"کانال با ایدی عددی {event.fwd_from.from_id.channel_id} و لینک {Link.full_chat.exported_invite.link} به لیست چنل های قفل شده اضافه شد :)\n\n\nبه پنل مدیریت بازگشتید", buttons=BotTextButton.creator_panel)
                            else:
                                await client.send_message(event.sender_id, "رفیق مثل اینکه منو ادمین کانال نکردی\nلطفا اول منو ادمین کن بعد پیامو فوروارد کن", buttons=BotTextButton.cancel_procec)
                        else:
                            await client.send_message(event.sender_id, "🤭 این کانال در لیست کانال های قفل شده هست 🤖", buttons=BotTextButton.cancel_procec)
                    except AttributeError:
                        await client.send_message(event.sender_id, "❌ پیام رو از کانال برام بفرست نه از چیز دیگه , فقط و فقط از کانال مورد نظرت 😐", buttons=BotTextButton.cancel_procec)
                    except ChannelPrivateError:
                        await client.send_message(event.sender_id, "❌ هنوز منو توی چنل ادمین نکردی سلطان\nگفتم بهت که اول تو کانال ادمینم کن بعد فوروارد کن ❌", buttons=BotTextButton.cancel_procec)

                    except Exception as ex:
                        print(ex,"ggg2")
                else:
                    await client.send_message(event.sender_id, "❌ جناب برای اضافه کردن کانال به لیست لطفا ابتدا اموزش رو بخونید سپس دست به کار بشید ❌\n⭕️ شما پیام رو از کانال فوروراد نکردید ⭕️", buttons=BotTextButton.cancel_procec)

            case (Step.REMOVE_CHANNEl):

                if event.message.message.isnumeric():
                    Channels = await Database.channel_list()
                    if int(event.message.message) in Channels:
                        await Database.del_channel(int(event.message.message))
                        del Limit.Limit[str(event.sender_id)]
                        await client.send_message(event.sender_id, f"کانال با ایدی عددی {event.message.message} از لیست کانال های قفل شده حذف شد\n\nبه پنل مدیریت بازگشتید", buttons=BotTextButton.creator_panel)
                    else:
                        await client.send_message(event.sender_id, "دوست عزیز این ایدی عددی اصلا در لیست وجود ندارد لطفا دقت کنید", buttons=BotTextButton.cancel_procec)
                else:
                    await client.send_message(event.sender_id, "لطفا ایدی عددی کانال رو ارسال کنید غیر این چیزی ارسال نکنید", buttons=BotTextButton.cancel_procec)

            case (Step.ADD_ADMIN):

                if event.fwd_from:
                    try:
                        Admins = await Database.admin_list()
                        if int(event.fwd_from.from_id.user_id) not in Admins:
                            await Database.add_admin(int(event.fwd_from.from_id.user_id))
                            del Limit.Limit[str(event.sender_id)]
                            await client.send_message(event.sender_id, f"ادمین با ایدی عددی {event.fwd_from.from_id.user_id} به لیست ادمین ها اضافه شد\n\nبه پنل مدیریت بازگشتید", buttons=BotTextButton.creator_panel)
                        else:
                            await client.send_message(event.sender_id, "ایشان در لیست ادمین ها حضور دارد", buttons=BotTextButton.cancel_procec)

                    except AttributeError:
                        await client.send_message(event.sender_id, "اوه یه مشکلی پیش اومد\nمیتونه 2 تا دلیل داشته باشه\n1️⃣ پیام رو از شخص نفرستادی و از جای دیگه فوروارد زدی 🤨\n2️⃣ فوروارد شخص بسته است و نمیشه ایدی عددیشو دراورد , پس پیشنهاد من اینه ایدی عددیشو درار بفرست برام تا اضافش کنم , برای این کار میتونی ازین ربات استفاده کنی 🥹\n🆔 @usinfobot", buttons=BotTextButton.cancel_procec)

                elif event.message.message.isnumeric():
                    try:
                        await client.get_entity(PeerUser(int(event.message.message)))
                        Admins = await Database.admin_list()
                        if int(event.message.message) not in Admins:
                            await Database.add_admin(int(event.message.message))
                            del Limit.Limit[str(event.sender_id)]
                            await client.send_message(event.sender_id, f'ادمین با ایدی عددی {str(event.message.message)} به لیست ادمین ها افزوده شد', buttons=BotTextButton.creator_panel)
                        else:
                            await client.send_message(event.sender_id, "ایشان در لیست ادمین ها حضور دارد قربان", buttons=BotTextButton.cancel_procec)
                    except ValueError:
                        await client.send_message(event.sender_id, "این ایدی عددی متعلق به کسی نیست و فیکه :)", buttons=BotTextButton.cancel_procec)
                else:
                    await client.send_message(event.sender_id, "جناب لطفا اموزش رو مطالعه کنید دوباره سپس اقدام کنید , یا پیام رو از شخص فوروراد کنید یا ایدی عددی ایشان رو وارد کنید چیزی خارج از این نباشه", buttons=BotTextButton.cancel_procec)

            case (Step.REMOVE_ADMIN):

                if event.message.message == event.message.message or event.sender_id != event.sender_id:
                    return False
                elif event.message.message == "❌ کنسل کردن ❌":
                    del Limit.Limit[str(event.sender_id)]
                    await client.send_message(event.sender_id, "عملیات لغو شد\n\nبه پنل مدیریت بازگشتید", buttons=BotTextButton.creator_panel)
                elif event.message.message.isnumeric():
                    Admins = await Database.admin_list()
                    if int(event.message.message) in Admins:
                        await Database.del_admin(int(event.message.message))
                        del Limit.Limit[str(event.sender_id)]
                        await client.send_message(event.sender_id, f"ادمین با ایدی عددی {event.message.message} از لیست ادمین ها حذف شد\n\nبه پنل مدیریت بازگشتید", buttons=BotTextButton.creator_panel)
                    else:
                        await client.send_message(event.sender_id, f"ادمینی با این ایدی عددی اصلا در لیست ادمین ها حضور ندارد قربان", buttons=BotTextButton.cancel_procec)

                else:
                    await client.send_message(event.sender_id, f"جناب لطفا ایدی عددی رو ارسال کنید و به شکل عدد باشه فقط :|", buttons=BotTextButton.cancel_procec)

            case (Step.INCREASES_BALANCE_FOR_ALL):

                if event.message.message.isnumeric():

                    del Limit.Limit[str(event.sender_id)]
                    await client.send_message(event.sender_id, "عملیات موفقیت امیز بود", buttons=BotTextButton.creator_panel)
                    await Database.add_point_to_all(int(event.message.message), client)

                else:

                    await client.send_message(event.sender_id, "(عددی مثبت)لطفا مقدار را به صورت عددی وارد کنید", buttons=BotTextButton.cancel_procec)

            case (Step.DEDUCT_BALANCE_FROM_ALL):

                if event.message.message.isnumeric():
                    del Limit.Limit[str(event.sender_id)]
                    await client.send_message(event.sender_id, "عملیات کسر سکه موفقیت امیز بود", buttons=BotTextButton.creator_panel)
                    await Database.del_point_at_all(int(event.message.message), client)
                else:
                    await client.send_message(event.sender_id, "لطفا به صورت عدد بده", buttons=BotTextButton.cancel_procec)

            case (Step.INCREASES_BALANCE):

                if len((event.message.message).split(":")) == 2:
                    Message = event.message.message.split(":")
                    UserID, NumberPoint = str(Message[0].replace(
                        " ", "")), str(Message[1].replace(" ", ""))
                    if UserID.isnumeric() and NumberPoint.isnumeric():
                        UserList = await Database.user_list()
                        if int(UserID) in UserList:
                            del Limit.Limit[str(event.sender_id)]
                            await Database.add_point(UserID, NumberPoint)
                            await client.send_message(PeerUser(int(UserID)), f"شمار {NumberPoint} سکه گرفتی")
                            await client.send_message(event.sender_id, "عملیات موفقیت امیز بود", buttons=BotTextButton.creator_panel)
                        else:
                            await client.send_message(event.sender_id, f"یوزر ایدی {UserID} در دیتابیس وجود ندارد", buttons=BotTextButton.cancel_procec)
                    else:
                        await client.send_message(event.sender_id, "فقط با فرمت \nUserID : Number", buttons=BotTextButton.cancel_procec)
                else:
                    await client.send_message(event.sender_id, "فقط با فرمت \nUserID : Number", buttons=BotTextButton.cancel_procec)

            case (Step.DEDUCT_BALANCE):

                if len((event.message.message).split(":")) == 2:
                    Message = event.message.message.split(":")
                    UserID, NumberPoint = str(Message[0].replace(
                        " ", "")), str(Message[1].replace(" ", ""))
                    if UserID.isnumeric() and NumberPoint.isnumeric():
                        UserList = await Database.user_list()
                        if int(UserID) in UserList:
                            del Limit.Limit[str(event.sender_id)]
                            await Database.del_point(UserID, NumberPoint)
                            await client.send_message(PeerUser(int(UserID)), f"شمار {NumberPoint} سکه از دست دادی")
                            await client.send_message(event.sender_id, "عملیات موفقیت امیز بود", buttons=BotTextButton.creator_panel)
                        else:
                            await client.send_message(event.sender_id, f"یوزر ایدی {UserID} در دیتابیس وجود ندارد", buttons=BotTextButton.cancel_procec)
                    else:
                        await client.send_message(event.sender_id, "فقط با فرمت \nUserID : Number", buttons=BotTextButton.cancel_procec)
                else:
                    await client.send_message(event.sender_id, "فقط با فرمت \nUserID : Number", buttons=BotTextButton.cancel_procec)

            case (Step.GET_USER_INFORMATIONS):

                if str(event.message.message).isnumeric():
                    if int(event.message.message) in await Database.user_list():
                        del Limit.Limit[str(event.sender_id)]
                        informations = await Database.all_informations(event.message.message)
                        try:
                            get_entity_user = await client.get_entity(PeerUser(int(event.message.message)))
                        except UserDeactivatedError:
                            get_entity_user = False
                        if get_entity_user != False:
                            await client.send_message(event.sender_id, f"""
👨‍💻 مشخصات کاربر به شرح زیر است 👇🏻:
🪄 وضعیت اکانت کاربر : <code>{'فعال ✅'}</code>
✍🏻 نام کاربر : <code>{get_entity_user.first_name}</code>
✍️ نام خانوادگی کاربر : <code>{get_entity_user.last_name if get_entity_user.last_name != None else '⭕️ نام خانوادگی ندارد ⭕️'}</code>
🔪 مهر اسکم : <b>{'ندارد ❌' if get_entity_user.scam == False else 'دارد ✅'}</b>
🚩 زبان برنامه تلگرام کاربر : <code>{get_entity_user.lang_code}</code>
🤙 یوزرنیم کاربر : <b>@{get_entity_user.username if get_entity_user.username != None else '❌ یوزرنیم ندارد ❌'}</b>
🔢 آیدی عددی کاربر : <code>{event.message.message}</code>
🔋 موجودی کاربر  : <code>{informations['Balance']} تومان</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>

--------------------------------🪬-------------------------------

♻️ به پنل مدیریت بازگشتید ♻️

🆔 @{BotConfig.bot_username}
""", buttons=BotTextButton.creator_panel, parse_mode='html')
                        else:
                            await client.send_message(event.sender_id, f"""
👨‍💻 مشخصات کاربر به شرح زیر است 👇🏻:
🪄 وضعیت اکانت کاربر : <code>{'غیر فعال ❌'}</code>
🔋 موجودی کاربر : <code>{informations['Balance']} تومان</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>

--------------------------------🪬-------------------------------

♻️ به پنل مدیریت بازگشتید ♻️

🆔 @{BotConfig.bot_username}""", buttons=BotTextButton.creator_panel, parse_mode='html')
                    else:
                        await client.send_message(event.sender_id, "این یوزر وجود ندارد", buttons=BotTextButton.cancel_procec)
                else:
                    await client.send_message(event.sender_id, f"❌ توجه کنید : لطفا فقط آیدی عددی کاربر را ارسال کنید نه چیز دیگری.\n\n🙏🏻 باتشکر.\n🆔 @{BotConfig.bot_username}", buttons=BotTextButton.cancel_procec)

            case (Step.SEND_TO_ALL | Step.FORWARD_TO_ALL):

                del Limit.Limit[str(event.sender_id)]
                forward_or_send = SendOrForward.send if (part == Step.SEND_TO_ALL) else SendOrForward.forward
                users = await Database.user_list()
                await send_to_all(
                    forward_or_send=forward_or_send,
                    message=event.message,
                    user_id_list=users
                )
