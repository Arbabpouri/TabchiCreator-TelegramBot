from telethon.custom import Message
import jdatetime
from asyncio import sleep
from telethon.types import PeerChannel
from telethon.tl.functions.channels import GetFullChannelRequest

from modules.handlers.step import Limit, Step
from modules.tools.forced_join import forced_to_join
from modules.buttons import BotTextButton, BotTextButtonStrings, UrlButton, BotInlineButton
from modules.app import client
from modules.database import Database
from config import BotConfig
from modules.enums.enums import TabchiTypes
from modules.models import *


class TextHandlers:

    @staticmethod
    async def user_move(event: Message) -> None:

        message = str(event.message.message)

        if (not await forced_to_join(event.sender_id)):
            return

        match (message):


            case (BotTextButtonStrings.start):

                if str(event.sender_id) in Limit.Limit : del Limit.Limit[str(event.sender_id)]
                await Database.add_user_to_database(event.sender_id)
                

                await client.send_message(event.sender_id, '''
                سلام کاربر گرامی، به ربات تبچی ساز عمو تبچی، پیشرفته ترین و قدرتمند ترین سیستم ساخت ربات تبلیغگر خوش آمدید.

        ربات های تبلیغاتی خود را با استفاده از سیستم  قدرتمند و هوشمند تبچی ساز عمو تبچی ساخته و مدیریت نمایید و بیشترین جذب و بازدهی را کسب کنید.

        امکانات ربات های ساخته شده با تبچی ساز عمو تبچی :

        1 - بدون یک ثانیه هنگی و خاموش
        2 - عدم هنگی
        3 - عضویت در 500 سوپرگروه و انجام تبلیغات
        4 - امکان مدیریت ربات در از طریق ربات تبچی ساز عمو تبچی
        5 - دارای امکان عضویت خودکار در سوپرگروه ها و گروه ها
        6 - مناسب برای انجام افزایش بازدهی کانال و فروش محصولات
        7 - دارای ارسال و فوروارد هوشمند ، انجام عملیات ها به صورت تکی و کلی حتی در صورت محدود شدن اکانت
        8 - امکان انتقال و یا فروش ربات به افراد دیگر
        9 - امکان مشاهده آمار ربات به صورت تکی و کلی
        10 - امکان افزودن کاربران جذب شده در ربات به گروه ها


        برای شروع بر روی دکمه '🛠 ساخت ربات جدید 🛠' کلیک نمایید.
                ''', buttons= BotTextButton.start_menu)

            case (BotTextButtonStrings.creat_new_bot):

                await client.send_message(event.sender_id, 'چه نوع رباتی براتون بسازم قربان؟', buttons=BotTextButton.choice_bot)

            case (BotTextButtonStrings.pro_tabchi | BotTextButtonStrings.manual_tabchi):

                type = TabchiTypes.pro if (message == BotTextButtonStrings.pro_tabchi) else TabchiTypes.manual
                price = await Database.bot_price(type)
                print(price)
                if await Database.check_point(event.sender_id) >= price['Bot']:
                    
                    await client.send_message(event.sender_id, "لطفا شماره اکانت را وارد کنید", buttons=BotTextButton.cancel_procec)
                    step = CreateNewTabchi(type=type, price=price, part=Step.GET_PHONE_NUMBER).dict()
                    Limit.Limit[str(event.sender_id)] = step

                else:

                    await client.send_message(event.sender_id, f"موجودی شما برای خرید ربات کافی نیست, قیمت ربات {price['Bot']} تومان است, از بخش فروشگاه بخر", buttons=BotTextButton.start_menu)

            case (BotTextButtonStrings.account):

                information = await Database.all_informations(event.sender_id)
                if information:
                    await client.send_message(event.sender_id, f"""
📊 - وضعیت حساب شما به شرح زیر است :
    
✍ نام شما : <code>{event.chat.first_name}</code>
🔢 ایدی عددی شما : <code>{event.sender_id}</code> 
🤑 موجودی شما : <code>{information['Balance']} تومان</code>
🎖 تعداد تبچی های پرو شما : <code>{information['BotNum']['Pro']}</code>
🏅 - تعداد تبچی های معمولی شما : <code>{information['BotNum']['Normal']}</code>
📅 تاریخ امروز : <b>{str(jdatetime.date.today()).replace('-', '/')}</b>
🕰 ساعت : <b>{str(jdatetime.datetime.now().strftime("%H:%M:%S"))}</b>

🆔 <b>@{BotConfig.bot_username}</b>
""", buttons=BotTextButton.start_menu, parse_mode="html")
                else:
                    await client.send_message(event.sender_id, "لطفا مجدد استارت کنید\n/start")

            case (BotTextButtonStrings.supporter):

                await client.send_message(event.sender_id, """
    🤔 راهنمای ارتباط با بخش پشتیبانی تبچی ساز عمو تبچی : 

 درصورتی که میخواهید مشکلی در ربات یا سیستم پرداخت گزارش کنید حتما یک اسکرین شات از #مشکل همراه با توضیحات ارسال کنید 
از سلام و احوال پرسی با پشتیبان خودداری کنید و مشکل خود را مطرح کنید.
برای پیگیری و اعتراض به مسدودی در ربات حتما دلیل #مسدود شدن خود را ذکر کنید.
ایدی پشتیبانی : @PoshtibaniJame

آیدی ربات جهت پشتیبانی افراد ریپورت :

@PoshtibaniJameBot

آیدی کانال اطلاع‌رسانی:
@TabchiProAds
    """, buttons=UrlButton.url_button('پشتیبان', 'http://t.me/PoshtibaniJame'))

            case (BotTextButtonStrings.help):

                await client.send_message(event.sender_id, '''
        🚦 راهنمای مهم 🚦

۱. تمامی خدماتی که در بستر ربات/سورس/پنل ارائه می‌شود به صورت لحظه‌ای تابع قوانین و محدودیت‌های لحظه‌ای تلگرام و پلتفرم ارائه دهنده می‌باشد. فلذا در صورت اختلالات یا دلیتی‌ها مجموعه‌ مسئولیتی ندارد.

۲. همه انواع پنل و ربات نیاز به سورس اختصاصی دارد که ما به شما این امتیاز می‌دهیم که در چهارچوب قوانین و سیاست‌های مجموعه از سورس‌های اختصاصی ما نهایت استفاده را ببری نه اینکه مالک آنها شوی !!!!

۳. همچنین ربات‌ها و پنلها قطعا نیاز به سرور یا هاست [ به عنوان سوخت وسیله نقلیه ] دارند و این مستلزم یه هزینه اندک می‌باشد که باید شما همکاری لازم به عمل آوردید و این همیشه در نظر داشته باشید.

۴. شما نیاز به داشتن هیچ دانش‌فنی ندارید و ما فقط جهت آگاهی شما کنارتون هستیم تا با کمک این سرویس‌ها کسب‌وکارتون در فضای مجازی توسعه دهید. در هزینه‌هاتون صرفه‌جویی کنید.

۵. ربات‌ها روی شماره‌های مجازی و حقیقی فعال [ به اصطلاح Run ] می‌شوند. مالک این شماره‌ها خود شما هستید و میتوانید روند فعالیت رو هر لحظه بررسی کنید.

۶. ما فقط ارائه دهنده ملک / ماشین هستیم !!! فلذا در زمان رانندگی شما ... اصلا اطلاعی نداریم سرنشین‌های شما چه کسانی هستند و شما در ماشینتون با چه لباسی نشستید و قرار به کجا بروید و.... [ حریم خصوصی شما در همه‌جا حفظ و لحاظ شده است ]

۷. حتما و حتما قبل از استفاده و حمله به قابلیت‌های ربات‌ها مطمئن شو به اندازه کافی راهنمایی شدی و سوالاتت پرسیدی ! در صورت استفاده غیراصولی ضرر‌های مالی متوجه خود شما خواهد شد .

۸. در صورت حذف یا دلیتی نگران چیزی نباشید. به سرعت میتوانید جایگزین کنید.

۹. خدمات ربات‌ها/پنل‌ها دائمی می‌باشد فقط شما باید همیشه در حفظ و نگهداری این ماشین و چک کردن سوخت و بنزینش کوشا باشید وگرنه قطع میشه دیگه !!!

۱۰. به طور کلی هر ربات یه بار توسط شما خریداری می‌شود و دائمی است و شما هر ماه موظف به پرداخت مجدد هزینه سرور هستید [ سوخت ربات ] که به نسبت پرداخت اولیه خیلی خیلی کمتر است. حدودا ⅓ یا ¼ مقدار اولیه ✅👌
        ''', buttons=BotTextButton.start_menu)

            case (BotTextButtonStrings.rules):

                await client.send_message(event.sender_id, '''
        سلام 🙋🏻‍♀🙋‍♂

🧲 ارائه خدمات بی‌نظیر  🧲

1. تبچی‌های پرو

2. تبچی ‌های معمولی

3. ربات‌های چتر

🔔 کاملا تابع قوانین پنل جامع خدمات به آدرس زیر می‌باشد.

❌ ثبت‌سفارش شما یعنی تایید و اطلاع‌کامل از قوانین می‌باشد ❌

@GhavanineJame ⬅️ کانال قوانین جامع
        ''', buttons=BotTextButton.start_menu)

            case (BotTextButtonStrings.shop):

                await client.send_message(event.sender_id, 'به فروشگاه خوش امدید', buttons=BotInlineButton.shop_item)

            case (BotTextButtonStrings.back_to_start_menu):
                await client.send_message(event.sender_id, 'به منو بازگشتید', buttons=BotTextButton.start_menu)

            case (BotTextButtonStrings.my_bots):

                button: list = await BotInlineButton.tabchis_list(int(event.sender_id))
                if (not button):
                    await client.send_message(event.chat_id, "شما رباتی ندارید")
                    return
                
                cancel_panel = BotInlineButton.close_tabchi_panel
                button.append(cancel_panel)

                await client.send_message(event.sender_id, f"""
پنل مدیریت تبجی ها با موفقیت برای شما باز شد✅🙏🏻
جهت تسریع و بهینه سازی در ربات برای کار با ربات اصلی(تبچی ساز)زمانی که در پنل مدیریت تبچی ها هستید از پنل خارج شوید
و دکه بستن پنل را بزنید تا از تبچی ساز بتوانید استفاده بفرمایید⚡️💎
@{BotConfig.bot_username}
""", buttons=button)
                step = WorkWithBot(part=Step.WORK_WITH_TABCHI).dict()
                Limit.Limit[str(event.sender_id)] = step


    @staticmethod
    async def admin_move(event: Message):

        message = str(event.message.message)

        match (message):

            case (BotTextButtonStrings.open_creator_panel):

                await client.send_message(event.sender_id, 'Welcome to panel', buttons=BotTextButton.creator_panel)

            case (BotTextButtonStrings.bot_status):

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
🆔 @{BotConfig.bot_username}
            """, buttons=BotTextButton.creator_panel, parse_mode='html')

            case (BotTextButtonStrings.channel_part):

                await client.send_message(event.sender_id, "به بخش چنل خوش امدید!\nچه کاری میتونم براتون بکنم ؟", buttons=BotTextButton.channel_panel)

            case (BotTextButtonStrings.add_channel):

                await client.send_message(event.sender_id, f"🌹 خب ببین {event.chat.first_name} کامل گوش بده ببین چی میگم.😎\n✅ برای افزودن قفل چنل باید این کاراییو که میگم  به درستی انجام بدی وگرنه نمیتونم کمکت کنم و شرمندت میشم.😢\n1️⃣ اولین کار اینه که منو (رباتو) توی چنلی که میخوای قفل شه ادمین کنی.\n2️⃣ دومین مرحله اینه که یه پیام (ترجیحا به صورت متن باشه) از همون چنل که منو ادمین کردی توش برام بفرستی تا بتونم مشخصاتشو در بیارم و قفل شم روش.\n3️⃣ قفل میشم روش و میتونی لذت ببری.\n🔴 #تذکر = یادت نره ربات رو از ادمینی در نیاری وگرنه از لیست چنلای قفل شده پاکش میکنم.🔴\n🆔 @{BotConfig.bot_username}", buttons=BotTextButton.cancel_procec)
                step = OnlySetPart(part=Step.ADD_CHANNEL).dict()
                Limit.Limit[str(event.sender_id)] = step

            case (BotTextButtonStrings.remove_channel):

                step = OnlySetPart(part=Step.REMOVE_CHANNEl).dict()
                Limit.Limit[str(event.sender_id)] = step

                Pack = {
                    "ChannelList": await Database.channel_list(),
                    "Channels": "",
                    "Num": 0
                }

                if Pack['ChannelList'] != []:

                    for i in Pack['ChannelList']:

                        Pack['Num'] += 1
                        ChannelLink = await client(GetFullChannelRequest(i))

                        if ChannelLink.full_chat.exported_invite != None:

                            Pack['Channels'] += f"{Pack['Num']} ) ID : {i} , Link : {ChannelLink.full_chat.exported_invite.link}\n\n"

                        else:

                            await Database.del_channel(i)
                            Pack['ChannelList'].remove(i)
                            await client.send_message(event.sender_id, f'چنلی به ایدی عددی {i} از قفل ربات ها برداشته شد زیرا ربات رو ازادمینی دراورده بود')
                            if Pack['ChannelList'] == []:
                                await client.send_message(event.sender_id, 'چنلی برای نمایش وجود ندارد')
                                break

                    if Pack['ChannelList'] != []:

                        await client.send_message(event.sender_id, f"خب یکی ایدی عددی هرکدام از چنل هارا که میخواهید حذف شود وارد کنید\n{Pack['Channels']}", buttons=BotTextButton.cancel_procec)
                        step = OnlySetPart(part=Step.REMOVE_ADMIN).dict()
                        Limit.Limit[str(event.sender_id)] = step

                    else:
                        await client.send_message(event.sender_id, "چنلی برای حذف کردن وجود ندارد جناب", buttons=BotTextButton.cancel_procec)
                else:
                    await client.send_message(event.sender_id, "چنلی برای حذف کردن وجود ندارد جناب", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.channels_list):

                Pack = {
                    "ChannelList": await Database.channel_list(),
                    "Channels": "",
                    "Num": 0
                }
                if len(Pack['ChannelList'])>0:
                    for i in Pack['ChannelList']:
                        Pack['Num'] += 1
                        ChannelLink = await client(GetFullChannelRequest(PeerChannel(i)))
                        print(ChannelLink.full_chat.stringify())
                        if ChannelLink.full_chat.admins_count != None:
                            Pack['Channels'] += f"{Pack['Num']} ) ID : {i} , Link : {ChannelLink.full_chat.exported_invite.link}\n\n"
                        else:
                            await Database.del_channel(i)
                            await client.send_message(event.sender_id, f'چنلی به ایدی عددی {i} از قفل ربات ها برداشته شد زیرا ربات رو ازادمینی دراورده بود')
                            if Pack['ChannelList'] == []:
                                await client.send_message(event.sender_id, 'چنلی برای نمایش وجود ندارد')
                                break

                    await client.send_message(event.sender_id, str(Pack['Channels']))
                else:
                    await client.send_message(event.sender_id, "چنلی برای نمایش وجود ندارد")

            case (BotTextButtonStrings.add_admin):

                await client.send_message(event.sender_id, f"🌹 خب ببین {event.chat.first_name} عزیز , برای اضافه کردن ادمین 2 تا روش داره که الان جفتشو برات توضیح میدم. 🫡\n1️⃣ روش اول ) ایدی عددی کاربر رو بفرستی تا من به ادمینا اضافش کنم. ✅\n🔺 #توجه : باید حتما ایدی عددی رو به صورت عدد بدی نری یوزرنیم رو بفرستی که ناراحت میشم. 🤭\n2️⃣ روش دوم ) یه پیام ازش فوروارد کن برام که اضافش کنم به لیست ادمینا. ✅\n🔺 #توجه : باید کاربر فورواردش باز باشه تا بتونم ایدی عددیشو درارم اگر بسته بهش بگو بازش کنه اگر نمیکنه از روش اول استفاده کن , ماهم اذیت نکن. 😀", buttons=BotTextButton.cancel_procec)
                step = OnlySetPart(part=Step.ADD_ADMIN).dict()
                Limit.Limit[str(event.sender_id)] = step

            case (BotTextButtonStrings.remove_admin):

                Pack = {
                    "AdminsList": await Database.admin_list(),
                    "Admins": "",
                    "Num": 0,
                }
                if Pack['AdminsList'] != []:
                    for i in Pack['AdminsList']:
                        Pack['Num'] += 1
                        Pack['Admins'] += f"{Pack['Num']} ) User ID : {i}\n\n"
                    await client.send_message(event.sender_id, f"از لیست ادمین ها ایدی عددی را انتخاب کرده و ارسال کنی\nتوجه کنید چیز دیگری جز این نباشد\n\n{Pack['Admins']}", buttons=BotTextButton.cancel_procec)
                    step = OnlySetPart(part=Step.REMOVE_ADMIN).dict()
                    Limit.Limit[str(event.sender_id)] = step
                    
                else:
                    await client.send_message(event.sender_id, "ادمینی وجود ندارد")

            case (BotTextButtonStrings.admins_list):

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

            case (BotTextButtonStrings.admin_part):

                await client.send_message(event.sender_id, 'به بخش ادمین خوش امدید\n\nچه کاری براتون انجام بدم سرورم', buttons=BotTextButton.admin_panel)

            case (BotTextButtonStrings.user_part):

                await client.send_message(event.sender_id, 'hi bro', buttons=BotTextButton.user_panel)

            case (BotTextButtonStrings.increases_point_for_all):

                step = OnlySetPart(part=Step.INCREASES_BALANCE_FOR_ALL).dict()
                Limit.Limit[str(event.sender_id)] = step
                await client.send_message(event.sender_id, "chanta bezanam?", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.deduct_point_from_all):

                step = OnlySetPart(part=Step.INCREASES_BALANCE_FOR_ALL).dict()
                Limit.Limit[str(event.sender_id)] = step
                await client.send_message(event.sender_id, "chanta kam konam?", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.increases_point):

                step = OnlySetPart(part=Step.INCREASES_BALANCE).dict()
                Limit.Limit[str(event.sender_id)] = step
                await client.send_message(event.sender_id, "user:amount", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.deduct_point):

                step = OnlySetPart(part=Step.DEDUCT_BALANCE).dict()
                Limit.Limit[str(event.sender_id)] = step
                await client.send_message(event.sender_id, "user_amount", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.user_informations):

                step = OnlySetPart(part=Step.GET_USER_INFORMATIONS).dict()
                Limit.Limit[str(event.sender_id)] = step
                await client.send_message(event.sender_id, "♻️ به بخش دریافت کامل اطلاعات کاربر خوش امدید 🔆\n\n‼️ لطفا برای دریافت مشخصات کاربر , آیدی عددی آن را ارسال بفرمایید.", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.sender_part):

                await client.send_message(event.sender_id, "چه نوعی", buttons=BotTextButton.sender_panel)

            case (BotTextButtonStrings.send_to_all | BotTextButtonStrings.forward_to_all):

                step = OnlySetPart(
                    part=Step.SEND_TO_ALL if (message == BotTextButtonStrings.send_to_all) else Step.FORWARD_TO_ALL
                ).dict()
                Limit.Limit[str(event.sender_id)] = step
                await client.send_message(event.sender_id, "پیامتو بده بدم به همه", buttons=BotTextButton.cancel_procec)

            case (BotTextButtonStrings.back_to_creator_panel):

                await client.send_message(event.chat_id, "به پنل خوش امدید", buttons=BotTextButton.creator_panel)

            case (BotTextButtonStrings.close_creator_panel):

                await client.send_message(event.chat_id, "به ربات خوش آمدید", buttons=BotTextButton.start_menu)
