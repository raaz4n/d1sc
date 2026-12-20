import requests
import base64
import hashlib
import json
import time
from datetime import datetime
MILLION = 1000000

# function that takes in challenge, salt, algo
# set the time as whatever it is currently
# go through a for loop with i (number) in range million and increment it
# if the salt + number == challenge then break
# the took would be equal to the current time - prev time

url1 = "https://backend.discord.id/challenge"

r = requests.get(url1)                          # push get request
data1 = r.json()
challenge = data1['challenge']                  # get all values that change - challenge, salt, signature
salt = data1['salt']
signature = data1['signature']
number = 0
took = 0

ts = time.time()                                # get current time
for i in range(MILLION):                        # for loop until million
    combination = salt + str(i)                 # in the source, am uses salt and number. we will do the same here
    encode = combination.encode('utf-8')        # encoding
    hashObj = hashlib.sha256(encode)            # sha256 algo
    hexHash = hashObj.hexdigest()               # joining hexes similar to the function in source
    if (hexHash == challenge):                  # if await am(salt, number) === challenge
        number = i                              # return number and took
        took = int((time.time() - ts) * 1000)   
        break

url2 = "https://backend.discord.id/lookup"
data2 = {'algorithm' : 'SHA-256',
         'challenge' : challenge,
         'number'    : number,
         'salt'      : salt,
         'signature' : signature,
         'took'      : took}

response = requests.post(url2, json={
    'discord_id' : 'XXX',
    'proof'      : base64.b64encode(json.dumps(data2).encode()).decode(),
    'token'      : 'XXX',
})
print(response.text)