from telethon import Button


class BotTextButtonStrings:

    start = "/start"
    open_creator_panel = "/panel"
    bot_status = "👥 آمار ربات 👥"
    channel_part = "📍 بخش چنل 📍"
    admin_part = "🪄 بخش ادمین 🪄"
    user_part = "🪩 بخش کاربر 🪩"
    sender_part = "📣 پیام رسانی 📣"
    close_creator_panel = "❌ بستن پنل مدیر ❌"
    add_admin = "💥 افزودن ادمین 💥"
    remove_admin = "🫧 حذف ادمین 🫧"
    admins_list = "❄️ لیست ادمین ها ❄️"
    back_to_creator_panel = "🔙 برگشت 🔙"
    increases_point_for_all = "🌬 سکه همگانی 🌬"
    deduct_point_from_all = "💧 کم کردن سکه کل 💧"
    increases_point = "🎊 ارسال سکه 🎊"
    deduct_point = "✂️ کم کردن سکه ✂️"
    user_informations = "💢 مشخصات کامل کاربر 💢"
    add_channel = "🧮 افزودن چنل 🧮"
    remove_channel = "🖇 حذف چنل 🖇"
    channels_list = "🗂 لیست چنل ها 🗂"
    forward_to_all = "📎 فوروارد همگانی"
    send_to_all = "🖇 پیام همگانی"
    cancel_process = "❌ کنسل کردن ❌"
    creat_new_bot = "🛠 ساخت ربات جدید 🛠"
    account = "🔐 حساب کاربری"
    my_bots = "🤖 ربات های من"
    help = "📑 راهنما"
    rules = "⚖️ قوانین"
    supporter = "☎️ پشتیبانی"
    pro_tabchi = "🎖 تبچی پرو"
    manual_tabchi = "🏅 تبچی معمولی"
    back_to_start_menu = "📍 برگشت"
    shop = "🛍 فروشگاه"
    


class BotTextButton:

    creator_panel = [
        [
            Button.text(BotTextButtonStrings.bot_status, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.channel_part, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.add_admin, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.user_part, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.sender_part, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.close_creator_panel, resize=True, single_use=True)
        ]
    ]

    admin_panel = [
        [
            Button.text(BotTextButtonStrings.add_admin, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.remove_admin, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.admins_list, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.back_to_creator_panel, resize=True, single_use=True)
        ]
    ]

    user_panel = [
        [
            Button.text(BotTextButtonStrings.increases_point_for_all, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.deduct_point_from_all, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.increases_point, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.deduct_point, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.user_informations, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.back_to_creator_panel, resize=True, single_use=True)
        ]
    ]

    channel_panel = [
        [
            Button.text(BotTextButtonStrings.add_channel, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.remove_channel, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.channels_list, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.back_to_creator_panel, resize=True, single_use=True)
        ]
    ]

    sender_panel = [
        [
            Button.text(BotTextButtonStrings.forward_to_all, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.send_to_all, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.back_to_creator_panel, resize=True, single_use=True)
        ]
    ]

    cancel_procec = [
        [Button.text(BotTextButtonStrings.cancel_process, resize=True, single_use=True)]
    ]

    start_menu = [
        [
            Button.text(BotTextButtonStrings.creat_new_bot, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.account, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.my_bots, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.help, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.rules, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.supporter, resize=True, single_use=False)
        ]
    ]

    choice_bot = [
        [
            Button.text(BotTextButtonStrings.pro_tabchi, resize=True, single_use=True),
            Button.text(BotTextButtonStrings.manual_tabchi, resize=True, single_use=True)
        ],
        [
            Button.text(BotTextButtonStrings.back_to_start_menu, resize=True, single_use=True)
        ]
    ]
