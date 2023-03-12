from json import loads, dumps
from os import path
if not path.exists('PayDatabase/Data.json'):
    open('PayDatabase/Data.json', 'a+').write(dumps(
        {},
        indent= 4
    ))
Data = loads(open("PayDatabase/Data.json", "r").read())
class PayData:
    def __init__(self, authority) -> None:
        self.authority = authority
    
    async def write(self,user_id, amount):
        if str(self.authority) not in list(Data.keys()):
            Data[str(self.authority)] = {
                "userId" : user_id,
                "amount" : amount
            }
            open("PayDatabase/Data.json", "w").write(dumps(
                Data,
                indent= 4
            ))
            return True
    
    async def seen(self):
        if str(self.authority) in list(Data.keys()):
            inform = Data[str(self.authority)]
            return inform
    
    async def remove(self):
        if str(self.authority) in list(Data.keys()):
            del Data[str(self.authority)]
            open("PayDatabase/Data.json", "w").write(dumps(
                Data,
                indent= 4
            ))
            return True
        