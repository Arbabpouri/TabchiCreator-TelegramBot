from telethon.events import CallbackQuery
from telethon.errors import *
from os import remove, unlink
from modules.buttons import (
    TabchiInlineButtonData, 
    BotInlineButton, 
    InlineTabchiButton, 
    BotTextButton,
    BotInlineButtonData,
)
from modules.enums.enums import TabchiTypes
from modules.handlers.step import Limit, Step
from modules.database import Database
from modules.app import client
from modules.source import Tabchi
from modules.models.step import PartPhoneType, GroupToGroup
from config import BotConfig

class InlineHandlers:


    @staticmethod
    async def user_move(event: CallbackQuery.Event) -> None:

        pass


    @staticmethod
    async def work_with_tabchi(event: CallbackQuery.Event) -> None:

        data = str(event.data.decode())
        
        try:
            

            if (data == BotInlineButtonData.close_tabchi_panel):

                await event.edit('پنل بسته شد', buttons=BotTextButton.start_menu)
                if (str(event.sender_id) in Limit.Limit): del Limit.Limit[str(event.sender_id)]
                return
            
            Uptime = await Database.get_bot(event.sender_id)
            type, phone = data.split("-")[::-1][:2]
            data_check = TabchiInlineButtonData(phone, type)
            
            if (not str(phone) in Limit.send_to_admin): Limit.send_to_admin[str(event.sender_id)] = False

            if (Uptime[phone]['Uptime'] <= 0):

                await event.answer('اشتراک این ربات تمام شده و نمیتوانید با ان کار کنید')
                return
            
            elif (data == data_check.back_to_bot_list):
                
                button = await BotInlineButton().tabchis_list(int(event.sender_id))
                await event.edit("بازگشتید", buttons=button)
                return
            
            elif (data.startswith(BotInlineButtonData.select_tabchi(phone, type))):

                button_creator = InlineTabchiButton(phone, type)
                button = button_creator.pro_main_panel if (type == TabchiTypes.pro) else \
                    button_creator.normal_keyboard
                
                await event.edit(
                    "به بخش کار با تبچی خوش امدید",
                    buttons=button
                )

            elif (data.startswith(data_check.cancel_order())):

                file_name = data_check.split("-")[2]
                await event.edit("سفارش کنسل شد.",buttons=BotTextButton.start_menu)
                await event.answer("DONE!", alert=True)
                unlink(file_name)

                if (str(event.sender_id) in Limit.Limit): del Limit.Limit[str(event.sender_id)]

            elif (data == data_check.send_to_group_member_pv_panel):

                Uptime = await Database.get_bot(event.sender_id)
                buttons = InlineTabchiButton(phone, type).pro_send_to_group_member_panel(event.sender_id)
                await event.edit('پنل مدیریت با موفقیت برای شما باز شد', buttons=buttons)

            elif (data == data_check.group_to_group_panel):

                buttons = InlineTabchiButton(phone, type).pro_group_to_group_panel
                await event.edit('پنل مدیریت با موفقیت برای شما باز شد', buttons=buttons)

            elif (data == data_check.config_account_panel):

                buttons = InlineTabchiButton(phone, type).config_acc_panel
                await event.edit('پنل مدیریت با موفقیت برای شما باز شد', buttons=buttons)

            elif (data == data_check.back_to_menu):
                buttons = InlineTabchiButton(phone, type).pro_main_panel if type.lower() == "pro" else InlineTabchiButton(phone, type).normal_keyboard
                await event.edit('پنل مدیریت با موفقیت برای شما باز شد', buttons=buttons)
            
            elif (phone in Limit.tabchi_limit): 
                    
                await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
                return
      
            elif (data == data_check.control_panel):
                
                buttons = InlineTabchiButton(phone, type).pro_main_panel if type.lower() == "pro" else InlineTabchiButton(phone, type).normal_keyboard
                await event.edit('پنل مدیریت با موفقیت برای شما باز شد', buttons=buttons)

            elif (data == data_check.send_to_active_group_memebrs):

                Limit.tabchi_limit.add(phone)
                await event.edit("صبر کنید")
                await Tabchi(str(phone), event.sender_id).connect()
                groups = await Tabchi(str(phone), event.sender_id).get_groupe_dialogs()

                if groups[1] != []:

                    group_name = ""

                    for i in groups[1]:
                        group_name += (f"<code>{i.name}</code>, ")

                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    message = await event.edit("اندکی صبر . . .")
                    await message.delete()
                    await client.send_message(event.sender_id, f"به ممبرای کدوم گروه پیام بدم؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                    step = PartPhoneType(part=Step.GET_GROUP_FOR_SEND_TO_MEMBERS_IN_GROUP, phone_number=phone, type=type).dict()
                    Limit.Limit[str(event.sender_id)] = step
                    
                    
                else:

                    await Tabchi(str(phone), event.sender_id).disconnect()
                    button = InlineTabchiButton(
                        phone_number=phone,
                        type=type
                    ).back_to_menu
                    await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=button)
                    Limit.tabchi_limit.remove(phone)
      
            elif (data == data_check.forward_to_active_group_memebrs):

                Limit.tabchi_limit.add(phone)
                await event.edit("صبر کنید")
                await Tabchi(str(phone), event.sender_id).connect()
                groups = await Tabchi(str(phone), event.sender_id).get_groupe_dialogs()
                if groups[1] != []:
                    group_name = ""
                    for i in groups[1]:
                        group_name += (f"<code>{i.name}</code>, ")
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    message = await event.edit("اندکی صبر . . .")
                    await message.delete()
                    await client.send_message(event.sender_id, f"به ممبرای کدوم گروه پیام بدم؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                    step = PartPhoneType(
                        part=Step.GET_GROUP_FOR_FORWARD_TO_MEMBERS_IN_GROUP,
                        phone_number=phone,
                        type=type
                    ).dict()
                    Limit.Limit[str(event.sender_id)] = step
                    
                else:
                    
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu)
                    Limit.tabchi_limit.remove(phone)

            elif (data == data_check.send_to_active_group_admins): 

                try:

                    if (not str(phone) in Limit.send_to_admin): Limit.send_to_admin[str(phone)] = False
                    else: Limit.send_to_admin[str(phone)] = not Limit.send_to_admin[str(phone)]
                                        
                    button = InlineTabchiButton(phone, type).pro_send_to_group_member_panel(Limit.send_to_admin[str(phone)])
                    await event.edit('تغییر یافت', buttons=button)
                    
                except Exception as ex:
                    print(ex)
            
            elif (data == data_check.active_group_members): 
                
                Limit.tabchi_limit.add(phone)
                await event.edit("صبر کنید")
                await Tabchi(str(phone), event.sender_id).connect()
                groups = await Tabchi(str(phone), event.sender_id).get_groupe_dialogs()
                if groups[1] != []:
                    group_name = ""
                    for i in groups[1]:
                        group_name += (f"<code>{i.name}</code>, ")
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    message = await event.edit("اندکی صبر . . .")
                    await message.delete()
                    await client.send_message(event.sender_id, f"لیست ممبرای کدومو درارم برات؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                    step = PartPhoneType(
                        part=Step.GET_GROUP_FOR_MEMBERS_LIST,
                        phone_number=phone,
                        type=type
                    ).dict()
                    Limit.Limit[str(event.sender_id)] = step
                    
                else:
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu)
                    Limit.tabchi_limit.remove(phone)

            elif (data == data_check.group_to_group): 

                Limit.tabchi_limit.add(phone)
                await event.edit("صبر کنید")
                await Tabchi(str(phone), event.sender_id).connect()
                groups = await Tabchi(str(phone), event.sender_id).get_groupe_dialogs()
                if groups[1] != []:
                    group_name = ""
                    for i in groups[1]:
                        group_name += (f"<code>{i.name}</code>, ")
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    message = await event.edit("اندکی صبر . . .")
                    await message.delete()
                    await client.send_message(event.sender_id, f"گروه مبدا کدام است؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                    
                    step = GroupToGroup(
                        part=Step.GET_FIRST_GROUP_FOR_GROUP_TO_GROUP,
                        phone_number=phone,
                        type=type,
                        first_group="",
                        second_group=""
                    ).dict()
                    Limit.Limit[str(event.sender_id)] = step
                    
                else:
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu)
                    Limit.tabchi_limit.remove(phone)

            elif (data == data_check.tabchi_status):
                
                if phone in Limit.tabchi_limit:
                    await event.answer('این ربات درحال انجام یک کار است لطفا بعدا تلاش کنید')
                    return
                
                Limit.tabchi_limit.add(phone)
                await event.edit('لطفا منتظر بمانید')
                await Tabchi(phone, event.sender_id).connect()
                pv = await Tabchi(phone, event.sender_id).get_pv_dialogs()
                groupe = await Tabchi(phone, event.sender_id).get_groupe_dialogs()
                await event.edit((
                    f"pv : {len(pv[1])}"
                    f"groupe: {len(groupe[1])}"
                    ),
                    buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu
                )
                await Tabchi(phone, event.sender_id).disconnect()
                Limit.tabchi_limit.remove(phone)
                    
            elif (data == data_check.account_informations):

                Limit.tabchi_limit.add(phone)
                await event.edit('لطفا کمی صبر کنید')
                await Tabchi(phone, event.sender_id).connect()
                stats = await Tabchi(phone, event.sender_id).stats()
                await event.edit((
                    f"🤵‍♂️ نام اکانت : {stats['first_name']}\n\n"
                    f"👨‍👩‍👧‍👦 نام خانوادگی : {stats['last_name']}\n\n"
                    f"🔢 ایدی عددی : {stats['user_id']}\n\n"
                    f"🆔 یوزرنیم : @{stats['username']}\n\n"
                    f"📱 شماره تلفن : +{stats['phone']}\n\n"
                    f"⏳ اشتراک : {stats['uptime']} روز دیگر\n\n"
                    f"⁉️ نوع : {stats['type']}\n\n"
                    f"@{BotConfig.bot_username}"
                    ),
                    buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu
                )
                await Tabchi(phone, event.sender_id).disconnect()
                Limit.tabchi_limit.remove(phone)
            
            elif (data == data_check.change_first_name):

                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "اسم چی بزارم", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.CHANGE_FIRST_NAME,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.change_last_name):
                
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "نام خانوادگی چی بزارم", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.CHANGE_LAST_NAME,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.send_to_dialogs):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "پیامت رو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.SEND_MESSAGE_TO_ALL,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.forward_to_dialogs):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "پیامت رو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.FORWARD_MESSAGE_TO_ALL,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.change_profile):

                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "عکسو بده بیاد", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.CHANGE_PROFILE,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.change_biography):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "بیو رو بده", buttons= BotTextButton.cancel_procec)
                
                step = PartPhoneType(
                    part=Step.CHANGE_BIO,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.change_username):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "یوزرنیمو بدون @ بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.CHANGE_USERNAME,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.join_to_group):

                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "لینک گروهو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.JOIN_TO_GROUP,
                    phone_number=phone,
                    type=type
                ).dict()
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.left_the_group):
                Limit.tabchi_limit.add(phone)
                await event.edit("صبر کنید")
                await Tabchi(str(phone), event.sender_id).connect()
                groups = await Tabchi(str(phone), event.sender_id).get_groupe_dialogs()

                if groups[1] != []:

                    group_name = ""
                    for i in groups[1]:
                        group_name += (f"<code>{i.name}</code>, ")
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    message = await event.edit("اندکی صبر . . .")
                    await message.delete()
                    await client.send_message(event.sender_id, f"از کدوم لفت بدم؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                    step = PartPhoneType(
                        part=Step.LEFT_THE_GROUP,
                        phone_number=phone,
                        type=type
                    )
                    Limit.Limit[str(event.sender_id)] = step
                        
                else:
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu)
                    
                    Limit.tabchi_limit.remove(phone)

            elif (data == data_check.add_pv_members_to_group):
                Limit.tabchi_limit.add(phone)      
                await Tabchi(str(phone), event.sender_id).connect()
                groups = await Tabchi(str(phone), event.sender_id).get_groupe_dialogs()
                if groups[1] != []:
                    group_name = ""
                    for i in groups[1]:
                        group_name += (f"<code>{i.name}</code>, ")
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    message = await event.edit("اندکی صبر . . .")
                    await message.delete()
                    await client.send_message(event.sender_id, f"به کدوم گروه اد کنم؟\n\n\n\n{group_name}", buttons= BotTextButton.cancel_procec, parse_mode= 'html')
                    step = PartPhoneType(
                        part=Step.ADD_MEMBER_TO_GROUPE,
                        phone_number=phone,
                        type=type
                    )
                    Limit.Limit[str(event.sender_id)] = step
                    
                else:
                    await Tabchi(str(phone), event.sender_id).disconnect()
                    Limit.tabchi_limit.remove(phone)
                    await event.edit("ربات درون هیچ گروهی عضو نیست قربان", buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu)
                         
            elif (data == data_check.send_to_pvs):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "پیامت رو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.SEND_TO_PVS,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.send_to_groups):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "پیامت رو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.SEND_TO_GROUPS,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.forward_to_pvs):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "پیامت رو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.FORWARD_TO_PVS,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.forward_to_groups):
                message = await event.edit("اندکی صبر . . .")
                await message.delete()
                await client.send_message(event.sender_id, "پیامت رو بده", buttons= BotTextButton.cancel_procec)
                step = PartPhoneType(
                    part=Step.FORWARD_TO_GROUPS,
                    phone_number=phone,
                    type=type
                )
                Limit.Limit[str(event.sender_id)] = step

            elif (data == data_check.clear_account):
                Limit.tabchi_limit.add(phone)
                await event.edit('لطفا کمی صبر کنید', buttons=BotTextButton.start_menu)
                await Tabchi(phone, event.sender_id).connect()
                stats = await Tabchi(phone, event.sender_id).clear_acc()
                await client.send_message(event.sender_id, f"ربات پاکسازی شد", buttons=InlineTabchiButton(phone_number=phone, type=type).back_to_menu)
                await Tabchi(phone, event.sender_id).disconnect()
                Limit.tabchi_limit.remove(phone)
                        
        except AuthKeyUnregisteredError:

            await Tabchi(phone, event.sender_id).disconnect()
            remove(fr'./sessions/{phone}.session')
            await client.send_message(event.sender_id, 'ربات رو از اکانت بیرون انداختی در نتیجه ما این ربات رو از دیتابیس حذف میکنیم , موفق باشید', buttons=await BotInlineButton().tabchis_list(event.sender_id))
            await Database.delete_bot(event.sender_id, phone)
            if (str(event.sender_id) in Limit.tabchi_limit): Limit.tabchi_limit.remove(phone)
            
        except UserDeactivatedBanError:

            await Tabchi(phone, event.sender_id).disconnect()
            remove(fr'./sessions/{phone}.session')
            await client.send_message(event.sender_id, 'متاسفیم اکانت شما توسط تلگرام دیلیت شده است', buttons=await BotInlineButton.tabchis_list(event.sender_id))
            await Database.delete_bot(event.sender_id, phone)
            if (str(event.sender_id) in Limit.tabchi_limit): Limit.tabchi_limit.remove(phone)
            
        except FloodWaitError as e:

            await Tabchi(phone, event.sender_id).disconnect()
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=await BotInlineButton().tabchis_list(event.sender_id))
            if (str(event.sender_id) in Limit.tabchi_limit): Limit.tabchi_limit.remove(phone)

        except Exception as ex:

            try: await Tabchi(phone, event.sender_id).disconnect()
            except: pass
            await client.send_message(event.sender_id, f'ربات به مدت {e.seconds} توسط تلگرام محدود شده', buttons=await BotInlineButton().tabchis_list(event.sender_id))
            if (str(event.sender_id) in Limit.tabchi_limit): Limit.tabchi_limit.remove(phone)




        
        
    #         if data == "BuyBot": await event.edit('به بخش خرید ربات خوش امدید انتخاب کنید', buttons= Buttons.BuyBotMenu)

    #         elif data == "SharjPanel":await event.edit('به بخش شارژ خوش امدید, انتخاب کنید', buttons= await Buttons.SharjMenu(event.sender_id))
            
    #         elif data == "CustomSharj":
    #             await event.edit("چقدر میخوای شارژ کنی (به تومان بگو)؟", buttons= Buttons.CancelProcec)
    #             UserResponsive.append(event.sender_id)
    #             ResponsivePack['get_informations'][str(event.sender_id)] = {
    #                 "part" : "get_custom_cash"
    #             }
            
    #         elif data == "ExtensionBot": await event.edit('به بخش تمدید اشتراک خوش امدید', buttons= Buttons.ExtensionMenu)
                
    #         elif data == "BackToShopItem": await event.edit('به بخش اول بازگشتید', buttons= Buttons.ShopItem)
            
    #         elif data == "BackToBuyBotMenu": await event.edit('به بخش خرید بازگشتید', buttons= Buttons.BuyBotMenu)
            
    #         elif data == "BuyTabchi": await event.edit('به بخش خرید تبچی خوش امدید', buttons= Buttons.BuyTabchi)
            
    #         elif data == "ExtensionTabchi":
    #             but = await Buttons.tabchis_list(event.sender_id)
    #             if but[0] == True: await event.edit('به بخش تمدید تبچی خوش امدید', buttons= but[1])
                    
    #             elif but[0] == False: await event.edit('شما تبچی ندارید', buttons= but[1])
            
    #         elif data == "BackToExtensionMenu": await event.edit('به بخش تمدید ربات برگشتید', buttons= Buttons.ExtensionMenu)
            
    #         elif data == "BackToTabchiList": await event.edit('به بخش لیست تبچی هایتان برگشتید', buttons= await Buttons.tabchis_list(event.sender_id))
            
    #         elif data == "BuyProTabchi":
    #             await event.edit("چنتا میخوای؟", buttons= Buttons.CancelProcec)
    #             UserResponsive.append(event.sender_id)
    #             ResponsivePack['get_informations'][str(event.sender_id)] = {
    #                 "part" : "get_num_bot",
    #                 "type" : "pro"
    #             }
            
    #         elif data == "BuyNormalTabchi":
    #             UserResponsive.append(event.sender_id)
    #             await event.edit("چنتا میخوای؟", buttons= Buttons.CancelProcec)
    #             ResponsivePack['get_informations'][str(event.sender_id)] = {
    #                 "part" : "get_num_bot",
    #                 "type" : "normal"
    #             }

            
    #         elif data == data_check.startswith("SelectTabchiForExtension-"):
    #             data = data == data_check.replace("SelectTabchiForExtension-", "").split("-")
    #             await event.edit('چقدر شارژ شه؟', buttons= await Buttons.tabchi_extension(data[0], data[1]))
            
    #         elif data == data_check.startswith("Extension-"):
    #             data = data == data_check.replace("Extension-", "").split("-")
    #             balance = await Database.all_informations(event.sender_id)
    #             balance = balance['Balance']
    #             price = await Database.bot_price(data[2])
    #             price = price[data[0]]
    #             if balance >= price:
    #                 await Database.add_uptime(event.sender_id, data[1], int(data[0]) * 1440)
    #                 await Database.del_point(event.sender_id, price)
    #                 await event.edit(f'تمدید با موفقیت انجام شد, ربات تبچی با شماره {data[1]} به مدت {data[0]} روز شارژ شد')
    #             else:
    #                 event.edit('موجودی کافی نیست ابتداموجودی خود را افزایش دهید', buttons= Buttons.ShopItem)

