import requests

# For timestamp
import datetime

# Calculating the hash
# in order to add digital
# fingerprints to the blocks
import hashlib

# To store data
# in our blockchain
import json

# Flask is for creating the web
# app and jsonify is for
# displaying the blockchain
from flask import Flask, jsonify

try:
    r1 = requests.get('http://127.0.0.1:5000/get_chain')
    print(r1.text)
except:
    pass