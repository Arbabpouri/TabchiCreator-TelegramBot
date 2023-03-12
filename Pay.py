from flask import Flask, request, redirect
from requests import post
from Database.Database import Database
from config.config import Config
from hashing.EncryptDecrypt import Hashing
from PayDatabase.PayDatabase import PayData
import asyncio
app = Flask(__name__)
# -------------------------------- --------------------------------
        
@app.route("/", methods=['GET'])
def redir():
    
    return app.redirect(f"/GenLink?ID=BadReq")

@app.route("/GetData", methods=['GET'])
def app_req():
    args = request.args
    if "Status" in list(args) and "Authority" in list(args):
        Data = asyncio.run(PayData(args.get("Authority")).seen())
        print(Data)
        url = "https://api.zarinpal.com/pg/v4/payment/verify.json"
        informations = {
            "merchant_id" : Config["merchant_id"],
            "amount" : int(Data["amount"]),
            "authority" : args.get("Authority"),
        }
        verify = post(
            url= url,
            data= informations).json()
        asyncio.run(PayData(args.get("Authority")).remove())
        if verify["errors"]["code"] == 100:
            asyncio.run(Database.add_point(Data["userId"], int(Data["amount"]) // 10))
            return "<p>پرداخت موفقیت امیز بود, موجودی شما افزایش یافت</p>"
        elif verify["errors"]["code"] == -51: return '<p>پرداخت ناموفق بود</p>'
        elif verify["errors"]["code"] == 101: return "<p>پرداخت موفقیت امیز بود, موجودی شما افزایش یافت</p>"
        else: return '<p>مشکلی رخ داد, به پشتیبانی گزارش دهید<br>اگر مبلغی از شما کسر گردیده است و طی 24 ساعت اینده به حساب شما بازنگشت با پشتیبانی در ارتباط باشید</p>'

    else:
        return "<p>مشکل درگاه زرین پال</p>"
     
@app.route("/GenLink", methods=['GET'])
def app_get():
    args = request.args
    if "ID" in list(args):
        
        IDValue = args.get("ID")
        if IDValue == "BadReq":return "<p>Bad Request</p>"

        else:
            Data = asyncio.run(Hashing.decoder(IDValue))
            Data = str(Data).split("-")
            Users = list(asyncio.run(Database.user_list()))
            if len(Data) != 2 or Data[0] not in Users: Users = 0; return "Bad ID"
            else:

                url = "https://api.zarinpal.com/pg/v4/payment/request.json"
                
                informations = {
                    "merchant_id" : Config["merchant_id"],
                    "amount" : int(Data[1]) * 10,
                    "description": "خرید ربات",
                    "callback_url" : f"{Config['HttpsOrHttp']}://{Config['Domain']}/GetData"
                }
                

                
                req_to_zarinpal = post(
                    url= url,
                    data= informations
                )
                
                
                if req_to_zarinpal.status_code != 200: 
                    return "<h1>Bad Request</h1>"
                else:
                    req_data = req_to_zarinpal.json()
                    if req_data["data"] != []:
                        asyncio.run(PayData(req_data['data']['authority']).write(
                            user_id= Data[0],
                            amount= int(Data[1]) * 10
                        ))
                        return redirect(f"https://www.zarinpal.com/pg/StartPay/{req_data['data']['authority']}")
                    
                    else: return "<p>ارور, به پذیرنده اطلاع دهید</p>"
                    
                    
    
    else:return "<h1>Bad Query</h1>"
        

if "__main__" == __name__:
    
    app.run(debug= True)