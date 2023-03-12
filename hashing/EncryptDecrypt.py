from base64 import b64decode, b64encode

class Hashing:
    async def encoder(userId, amount):

        if str(userId).isnumeric and str(amount).isnumeric:
            informations = f"{userId}-{amount}"
            encode = b64encode(informations.encode())
            return encode.decode()
        else:
            print('userid or amount not number')
            return False
        
    async def decoder(data):
        decode = b64decode(str(data).encode())
        return decode.decode()





