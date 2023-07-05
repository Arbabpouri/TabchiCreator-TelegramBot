from telethon import Button
from math import ceil
from typing import List

from modules.database import Database
from modules.enums.enums import TabchiExtensionTime, TabchiTypes
from modules.handlers.step import Limit


class BotInlineButtonData:

    buy_bot = "BOY-BOT"
    charge_panel = "CHARGE-PANEL"
    extension_bot = "EXTENSION-BOT"
    buy_tabchi = "BUY-TABCHI"
    back_to_shop_item = "BACK-TO-SHOP-ITEM"
    buy_pro_tabchi = "BUY-PRO-TABCHI"
    buy_manual_tabchi = "BUY-MANUAL-TABCHI"
    back_to_buy_bot_menu = "BACK-TO-BUY-BOT-MENU"
    extension_tabchi = "EXTENSION-TABCHI"
    back_to_extension_menu = "BACK-TO-EXTENSION-MENU"
    back_to_tabchi_extension_menu = "BACK-TO-TABCHI-EXTENSION-MENU"
    back_to_tabchi_list = "BACK-TO-TABCHI-LIST"
    close_tabchi_panel = "CLOSE-TABCHI-PANEL"
    

    @staticmethod
    def select_tabchi_for_extension(day, phone_number, bot_type):

        if (day is None or
            phone_number is None or
            bot_type is None
        ):
            return "Extension-"

        data = f"Extension-{day}-{phone_number}-{bot_type}"
        return data
    
    @staticmethod
    def select_tabchi(phone_number, type):

        if (phone_number is None or
            type is None
        ):
            return "SELECT-TABCHI-"

        data = f"SELECT-TABCHI-{phone_number}-{type}"
        return data


class BotInlineStrings:

    buy_bot = "🤖 خرید ربات"
    charge_panel = "🔋 شارژ پنل"
    extension_bot = "♻️ تمدید ربات"
    tabchi_bot = "📨 ربات تبچی"
    back_to_item_shop = "🔙 برگشت به قبل"
    pro_tabchi = "🎖 تبچی پرو"
    manual_tabchi = "🏅 تبچی عادی"
    back_to_buy_bot_menu = "🔙 برگشت به قبل"
    extension_tebchi = "📨 تمدید تبچی"
    back_to_extension_menu = "🔙 برگشت به قبل"
    select_tabchi = "🔶 انتخاب تبچی 🔶"
    phone_number = "شماره"
    tabchi_type = "نوع"
    service = "اشتراک"
    select = "انتخاب"
    back_to_tabchi_list = "برگشت به لیست تبچی ها"
    close_tabchi_panel = "بستن پنل"

    @staticmethod
    def _tabchi_type(type: str):

        text = f"🔅 {type}"
        return text

    @staticmethod
    def tabchi_end_time(time):

        text = f"⏱ {time}"
        return text

    @staticmethod
    def extension_days(day):

        text = f"🌞 {day} روز"
        return text


class TabchiInlineButtonsStrings:
    cancel_order = "کنسل سفارش"
    control_panel = "⚙️ پنل مدیریت اکانت"
    send_to_group_member_pv_panel = "✍️ پنل ارسال به پیوی"
    group_to_group_panel = "👥 پنل گروه به گروه"
    config_account_panel = "⚙️ پنل مدیریت اکانت"
    back_to_bot_list = "🔙 برگشت"
    change_profile = "🌄 تنظیم پروف"
    change_biography = "✍️ تنظیم بیو"
    change_username = "🆔 تنظیم یوزرنیم"
    tabchi_status = "📊 آمار"
    account_informations = "🗄 اطلاعات اکانت"
    change_first_name = "👤 تغییر نام"
    change_last_name = "👨‍👩‍👦 تغییر نام خانوادگی"
    clear_account = "🗑 پاکسازی اکانت"
    join_to_group = "➕عضویت در گروه"
    left_the_group = "➖ خروج از گروه"
    add_pv_members_to_group = "🫂  افزودن اعضای پیوی به گروه"
    send_to_dialogs = "🌐 ارسال به همه"
    forward_to_dialogs = "🌐 فوروارد به همه"
    send_to_pvs = "🔷 ارسال به پیوی ها"
    forward_to_pvs = "🔶 فوروارد به پیوی ها"
    send_to_groups =  "🔹 ارسال به گروه ها"
    forward_to_groups = "🔸 فوروارد به گروه ها"
    back_to_menu = "🔙 برگشت"
    active_group_members = "👥 اعضای فعال گروه"
    send_to_active_group_memebrs = "✉️ ارسال به اعضای فعال گروه"
    forward_to_active_group_memebrs = "✉️ فوروراد به اعضای فعال گروه"
    group_to_group = "👁‍🗨 پنل گروه به گروه"

    @staticmethod
    def send_to_active_group_admins(send_to_admin): return f"👨‍💻 ارسال به ادمین : {'✅' if (send_to_admin) else '❌'}"


class TabchiInlineButtonData:

    def __init__(self, phone_number: int | str, tabchi_type: TabchiTypes | str) -> None:

        self.phone_number = phone_number
        self.tabchi_type = tabchi_type
        self.control_panel = f"CONTROL-PANEL-{self.phone_number}-{self.tabchi_type}"
        self.send_to_group_member_pv_panel = f"SEND_TO_GROUP_MEMBER_PV_PANEL-{self.phone_number}-{self.tabchi_type}"
        self.group_to_group_panel = f"GROUP_TO_GROUP_PANEL-{self.phone_number}-{self.tabchi_type}"
        self.config_account_panel = f"CONFIG_ACCOUNT_PANEL-{self.phone_number}-{self.tabchi_type}"
        self.back_to_bot_list = f"BACK_TO_BOT_LIST-{self.phone_number}-{self.tabchi_type}"
        self.change_profile = f"CHANGE_PROFILE-{self.phone_number}-{self.tabchi_type}"
        self.change_biography = f"CHANGE_BIOGRAPHY-{self.phone_number}-{self.tabchi_type}"
        self.change_username = f"CHANGE_USERNAME-{self.phone_number}-{self.tabchi_type}"
        self.tabchi_status = f"TABCHI_STATUS-{self.phone_number}-{self.tabchi_type}"
        self.account_informations = f"ACCOUNT-INFORMATIONS-{self.phone_number}-{self.tabchi_type}"
        self.change_first_name = f"CHANGE_FIRST_NAME-{self.phone_number}-{self.tabchi_type}"
        self.change_last_name = f"CHANGE_LAST_NAME-{self.phone_number}-{self.tabchi_type}"
        self.clear_account = f"CLEAR_ACCOUNT-{self.phone_number}-{self.tabchi_type}"
        self.join_to_group = f"JOIN_TO_GROUP-{self.phone_number}-{self.tabchi_type}"
        self.left_the_group = f"LEFT_THE_GROUP-{self.phone_number}-{self.tabchi_type}"
        self.add_pv_members_to_group = f"ADD_PV_MEMBERS_TO_GROUP-{self.phone_number}-{self.tabchi_type}"
        self.send_to_dialogs = f"SEND_TO_DIALOGS-{self.phone_number}-{self.tabchi_type}"
        self.forward_to_dialogs = f"FORWARD_TO_DIALOGS-{self.phone_number}-{self.tabchi_type}"
        self.send_to_pvs = f"SEND_TO_PVS-{self.phone_number}-{self.tabchi_type}"
        self.forward_to_pvs = f"FORWARD_TO_PVS-{self.phone_number}-{self.tabchi_type}"
        self.back_to_menu = f"BACK_TO_MENU-{self.phone_number}-{self.tabchi_type}"
        self.active_group_members = f"ACTIVE_GROUP_MEMBERS-{self.phone_number}-{self.tabchi_type}"
        self.send_to_active_group_memebrs = f"SEND_TO_ACTIVE_GROUP_MEMEBRS-{self.phone_number}-{self.tabchi_type}"
        self.forward_to_active_group_memebrs = f"FORWARD_TO_ACTIVE_GROUP_MEMEBRS-{self.phone_number}-{self.tabchi_type}"
        self.send_to_active_group_admins = f"SEND_TO_ACTIVE_GROUP_ADMINS-{self.phone_number}-{self.tabchi_type}"
        self.group_to_group = f"GROUP_TO_GROUP-{self.phone_number}-{self.tabchi_type}"
        self.send_to_groups = f"SEND_TO_GROUPS-{self.phone_number}-{self.tabchi_type}"
        self.forward_to_groups = f"FORWARD-TO-GROUPS-{self.phone_number}-{self.tabchi_type}"
    
    @staticmethod
    def cancel_order(file_name: str | None = None) -> str:

        return f"CANCEL-ORDER-{file_name}"


class BotInlineButton:

    def __init__(self) -> None: 
        pass

    shop_item = [
        [
            Button.inline(BotInlineStrings.buy_bot, BotInlineButtonData.buy_bot),
            Button.inline(BotInlineStrings.charge_panel, BotInlineButtonData.charge_panel)
        ],
        [
            Button.inline(BotInlineStrings.extension_bot, BotInlineButtonData.extension_bot)
        ]
    ]

    close_tabchi_panel = [
        Button.inline(BotInlineStrings.close_tabchi_panel, BotInlineButtonData.close_tabchi_panel)
    ]
    
    buy_bot_menu = [
        [
            Button.inline(BotInlineStrings.tabchi_bot, BotInlineButtonData.buy_tabchi)
        ],
        [
            Button.inline(BotInlineStrings.back_to_item_shop, BotInlineButtonData.back_to_shop_item)
        ]
    ]
    
    buy_tabchi = [
        [
            Button.inline(BotInlineStrings.pro_tabchi, BotInlineButtonData.buy_pro_tabchi),
            Button.inline(BotInlineStrings.manual_tabchi, BotInlineButtonData.buy_manual_tabchi)
        ],
        [
            Button.inline(BotInlineStrings.back_to_buy_bot_menu, BotInlineButtonData.back_to_buy_bot_menu)
        ]
    ]
    
    extension_menu = [
        [
            Button.inline(BotInlineStrings.extension_tebchi, BotInlineButtonData.extension_tabchi)
        ],
        [
            Button.inline(BotInlineStrings.back_to_item_shop, BotInlineButtonData.back_to_shop_item)
        ]
    ]
    
    async def tabchis_list(self, user_id):

        Bots = await Database.get_bot(user_id)

        if (not Bots):
            
            return None
        
        else:

            button = [
                [
                    Button.inline(BotInlineStrings.select_tabchi)
                ],
                [
                    Button.inline(BotInlineStrings.phone_number),
                    Button.inline(BotInlineStrings.tabchi_type),
                    Button.inline(BotInlineStrings.service),
                    Button.inline(BotInlineStrings.select)
                ]
            ]
            
            for i in Bots:
                
                button.append(
                    [
                        Button.inline(str(i)),
                        Button.inline(BotInlineStrings._tabchi_type(Bots[i]['Type'])),
                        Button.inline(BotInlineStrings.tabchi_end_time(ceil(round(int(Bots[i]['Uptime'])*24/1440/24)))),
                        Button.inline(BotInlineStrings.select, BotInlineButtonData.select_tabchi(i, Bots[i]['Type']))
                    ]
                )
            
            button.append(
                
                self.close_tabchi_panel
                
            )

            return button
    
    @staticmethod
    async def tabchi_extension(phone_number, bot_type):

        button = [
            [
                Button.inline(BotInlineStrings.extension_days(TabchiExtensionTime.plan_one),
                              BotInlineButtonData.select_tabchi_for_extension(TabchiExtensionTime.plan_one, phone_number, bot_type))
            ],
            [
                Button.inline(BotInlineStrings.extension_days(TabchiExtensionTime.plan_two),
                              BotInlineButtonData.select_tabchi_for_extension(TabchiExtensionTime.plan_two, phone_number, bot_type))
            ],
            [
                Button.inline(BotInlineStrings.extension_days(TabchiExtensionTime.plan_three),
                              BotInlineButtonData.select_tabchi_for_extension(TabchiExtensionTime.plan_three, phone_number, bot_type))
            ],
            [
                Button.inline(BotInlineStrings.back_to_tabchi_list, BotInlineButtonData.back_to_tabchi_list)]
        ]
        
        return button


class InlineTabchiButton:

    def __init__(self, phone_number: str, type: TabchiTypes) -> None:

        self.phone_number = phone_number
        self.type = type
        self.data = TabchiInlineButtonData(phone_number=self.phone_number, tabchi_type=self.type)
        self.strings = TabchiInlineButtonsStrings()

    @property
    def normal_keyboard(self):

        return [
            [
                Button.inline(self.strings.config_account_panel, self.data.config_account_panel)
            ]
        ]

    @property
    def pro_main_panel(self):
        
        return [
            [
                Button.inline(self.strings.send_to_group_member_pv_panel, self.data.send_to_group_member_pv_panel),
                Button.inline(self.strings.group_to_group_panel, self.data.group_to_group_panel)
            ],
            [
                Button.inline(self.strings.config_account_panel, self.data.config_account_panel)
            ],
            [
                Button.inline(self.strings.back_to_bot_list, self.data.back_to_bot_list)
            ]
        ]

    @property
    def config_acc_panel(self):

        button = [
            [
                Button.inline(self.strings.change_profile, self.data.change_profile),
                Button.inline(self.strings.change_biography, self.data.change_biography),
                Button.inline(self.strings.change_username, self.data.change_username)
            ],
            [
                Button.inline(self.strings.tabchi_status, self.data.tabchi_status),
                Button.inline(self.strings.account_informations, self.data.account_informations)
            ],
            [
                Button.inline(self.strings.change_first_name, self.data.change_first_name),
                Button.inline(self.strings.change_last_name, self.data.change_last_name)
            ],
            [
                Button.inline(self.strings.clear_account, self.data.clear_account)
            ],
            [
                Button.inline(self.strings.join_to_group, self.data.join_to_group),
                Button.inline(self.strings.left_the_group, self.data.left_the_group)
            ],
            [
                Button.inline(self.strings.add_pv_members_to_group, self.data.add_pv_members_to_group)
            ],
            [
                Button.inline(self.strings.send_to_dialogs, self.data.send_to_dialogs),
                Button.inline(self.strings.forward_to_dialogs, self.data.forward_to_dialogs)
            ],
            [
                Button.inline(self.strings.send_to_pvs, self.data.send_to_pvs),
                Button.inline(self.strings.forward_to_pvs, self.data.forward_to_pvs)
            ],
            [
                Button.inline(self.strings.send_to_groups, self.data.send_to_groups),
                Button.inline(self.strings.forward_to_groups, self.data.forward_to_groups)
            ],
            [
                Button.inline(self.strings.back_to_menu, self.data.back_to_menu)
            ]
        ]

        return button
    
    
    def pro_send_to_group_member_panel(self, send_to_admin: int):

        send_to_admin = self.strings.send_to_active_group_admins(send_to_admin)

        button = [
            [
                Button.inline(self.strings.active_group_members, self.data.active_group_members)
            ],
            [
                Button.inline(self.strings.send_to_active_group_memebrs, self.data.send_to_active_group_memebrs),
                Button.inline(self.strings.forward_to_active_group_memebrs, self.data.forward_to_active_group_memebrs)
            ],
            [
                Button.inline(send_to_admin, self.data.send_to_active_group_admins)
            ],
            [
                Button.inline(self.strings.back_to_menu, self.data.back_to_menu)
            ]
        ]
        
        return button
    
    @property
    def pro_group_to_group_panel(self):

        button = [
            [
                Button.inline(self.strings.group_to_group, self.data.group_to_group)
            ],
            [
                Button.inline(self.strings.back_to_menu, self.data.back_to_menu)
            ]
        ]
        
        return button
    
    @property
    def back_to_menu(self):

        button = [
            Button.inline(self.strings.back_to_menu, self.data.back_to_menu)
        ]

        return button
    
    @property
    def back_to_bot_list(self):

        button = [
            Button.inline(self.strings.back_to_bot_list, self.data.back_to_bot_list)
        ]

        return button

    
    def cancel_order(self, file_name: str) -> List[Button]:

        button = [
            Button.inline(self.strings.cancel_order, self.data.cancel_order(file_name))
        ]

        return button
