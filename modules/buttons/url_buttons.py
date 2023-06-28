from telethon import Button

from config import BotConfig

Hashing = ...
class UrlButton:

    # async def SharjMenu(userId):
    #     Prices = [25000, 50000, 75000, 100000, 200000, 300000]
    #     Hash = {}
        
    #     for i in Prices:
    #         req = await Hashing.encoder(userId, i)
    #         Hash[str(i)] = req
    #     buttons = [
    #         [Button.url('💰 25,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={Hash["25000"]}'), Button.url('💰 50,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={Hash["50000"]}')],
    #         [Button.url('💰 75,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={Hash["75000"]}'), Button.url('💰 100,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={Hash["100000"]}')],
    #         [Button.url('💰 200,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={Hash["200000"]}'), Button.url('💰 300,000 هزار تومان', f'{Config["HttpsOrHttp"]}://{Config["Domain"]}:{Config["Port"]}/GenLink?ID={Hash["300000"]}')],
    #         [Button.inline('💰 مبالغ دلخواه', 'CustomSharj')],
    #         [Button.inline('🔙 برگشت به قبل', 'BackToShopItem')]
    #     ]
    #     return buttons

    @staticmethod
    def url_button(name: str, url: str) -> Button:

        button = [
            Button.url(name, url)
        ]
        return button


    