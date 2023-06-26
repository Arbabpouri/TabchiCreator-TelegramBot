from telethon.types import PeerUser
from modules.database import Database
from modules.app import client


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
        print("Error in cron job part :", ex)
