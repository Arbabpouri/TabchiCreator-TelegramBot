# if not path.exists(r"./sessions"):
#     makedirs("sessions")


       



    

    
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

