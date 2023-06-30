from telethon.errors import PhoneCodeEmptyError, PhoneCodeExpiredError
from telethon import TelegramClient
from os import remove, listdir
from shutil import copyfile
from random import choice

from modules.resiver.device import Informations
from modules.database import Database
from modules.enums.enums import TabchiTypes, Uptimes
from modules.errors.resiver import (
    ClientAlreadyExists, 
    ShortCode, 
    ClientNotFound,
    BadCode
)


clients = {}

class Generator:

    def __init__(self, PhoneNumber) -> None:

        self.phone_number = PhoneNumber
        self.informations = choice(Informations)
   
    async def send_code_request(self, type, user_id):

        if (str(type).lower() not in [TabchiTypes.manual.lower(), TabchiTypes.pro.lower()] or
            not str(user_id).isnumeric()):
            
            raise ValueError("type argumant should be in [pro, manual] or user_id should be integer")

        if str(self.phone_number) not in list(clients.keys()):

            api_id = int(self.informations["api_id"])
            api_hash = str(self.informations["api_hash"])
            device = str(self.informations["device_model"])
            app_version = str(self.informations["app_version"])
            system_version = str(self.informations["system_version"])
            lang_code = str(self.informations["lang_code"])

            try:

                clients[str(self.phone_number)] = {
                    "app": TelegramClient(
                        session=str(self.phone_number),
                        api_id=api_id,
                        api_hash=api_hash,
                        device_model=device,
                        app_version=app_version,
                        system_version=system_version,
                        lang_code=lang_code
                    ),
                    "user_id": int(user_id),
                    "api_id": api_id,
                    "api_hash": api_hash,
                    "device_model": device,
                    "app_version": app_version,
                    "system_version": system_version,
                    "lang_code": lang_code,
                    "type": str(type)
                }

            except Exception as ex:

                session = fr"{self.phone_number}.session"
                if (str(self.phone_number) in clients): del clients[str(self.phone_number)]
                if (session in listdir()): remove(session)

                raise ex
                
        else:

            del clients[str(self.phone_number)]
            raise ClientAlreadyExists("Client already exists, try agien.")
        
        client: TelegramClient = clients[str(self.phone_number)]["app"]

        try:
            
            await client.connect()
            request = await client.send_code_request(phone=str(self.phone_number))
            clients[str(self.phone_number)]["phone_code_hash"] = request.phone_code_hash
            await client.disconnect()
            return True
        
        except Exception as ex:

            await client.disconnect()

            session = fr"{self.phone_number}.session"
            if (str(self.phone_number) in clients): del clients[str(self.phone_number)]
            if (session in listdir()): remove(session)

            raise ex

    async def create_tabchi(self, Code):

        if (not str(Code).isnumeric and len(int(Code)) != 5):

            raise ShortCode("Code is short, len(code) != 5 or Code is not numberic")
        
        if (str(self.phone_number) in clients):

            client: TelegramClient = clients[str(self.phone_number)]["app"]

            try:
                
                await client.connect()
                await client.sign_in(
                    phone=str(self.phone_number),
                    code=int(Code),
                    phone_code_hash=str(clients[str(self.phone_number)]["phone_code_hash"])
                )

                # Add tabchi to database
                await Database.add_tabchi(
                    user_id=clients[str(self.phone_number)]["user_id"],
                    ApiID=clients[str(self.phone_number)]["api_id"],
                    ApiHash=clients[str(self.phone_number)]["api_hash"],
                    AppVersion=clients[str(self.phone_number)]["app_version"],
                    SystemVersion=clients[str(self.phone_number)]["system_version"],
                    Divice=clients[str(self.phone_number)]['device_model'],
                    type=clients[str(self.phone_number)]["type"],
                    PhoneNumber=str(self.phone_number),
                    Language=clients[str(self.phone_number)]["lang_code"],
                    Uptime=Uptimes.one_month,
                )
                await client.disconnect()
                copyfile(fr"{self.phone_number}.session", fr"./sessions/{self.phone_number}.session")
                remove(fr"{self.phone_number}.session")
                del clients[str(self.phone_number)]

                return True


            except (PhoneCodeEmptyError, PhoneCodeExpiredError):

                await client.disconnect()
                raise BadCode("Code not is True for login to account")

            except Exception as ex:


                try:
                    await clients[str(self.phone_number)].log_out()
                except :
                    pass
                
                await client.disconnect()
                session = fr"{self.phone_number}.session"
                if (str(self.phone_number) in clients): del clients[str(self.phone_number)]
                if (session in listdir()): remove(session)

                raise ex

        else:

            session = fr"{self.phone_number}.session"
            if (session in listdir()): remove(session)
            
            raise ClientNotFound("Client not found Error, try agien")
