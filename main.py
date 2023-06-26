# if not path.exists(r"./sessions"):
#     makedirs("sessions")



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


async def get_code(event):
    if event.message.message == ResponsivePack["get_code"][str(event.sender_id)][1] or event.message.message == '/start':
        return False

    elif event.message.message == "❌ کنسل کردن ❌" and event.sender_id not in GetCodeLimit:
        try:
            remove(fr"./sessions/{ResponsivePack['get_code'][str(event.sender_id)][3]}.session")
            if str(ResponsivePack['get_code'][str(event.sender_id)][3]) in list(clients.keys()): del clients[ResponsivePack['get_code'][str(event.sender_id)][3]]
        except Exception as ex:
            print(ex,"ggg1")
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

    
async def gay(event):

    data = event.data.decode()
    if data.startswith("cancel_order"):
        fname = data.split("|")[1]
        await event.edit("سفارش کنسل شد.",buttons=Buttons.StartMenu)
        await event.answer("DONE!",alert=True)
        os.unlink(fname)

        if str(event.sender_id) in list(ResponsivePack["get_informations"].keys()):
            del ResponsivePack["get_informations"][str(event.sender_id)]
        ResponsivePack["work_with_bot"].remove(event.sender_id)
        UserResponsive.remove(event.sender_id)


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
        
        elif data == "ExtensionBot": await event.edit('به بخش تمدید اشتراک خوش امدید', buttons= Buttons.ExtensionMenu)
            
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

