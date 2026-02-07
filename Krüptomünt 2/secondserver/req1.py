import requests
import json


#def get_
r1 = requests.get('http://127.0.0.1:5000/get_chain')
obj = json.loads(r1.text)
for blok in obj['chain']:
    print(blok['index'])
    print('////////////')