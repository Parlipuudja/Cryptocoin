# Python program to create Blockchain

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

### escape is for JS attacks
#from markupsafe import escape


import requests
import time

import socket
import threading

from time import sleep
import sys


#finding port

host = "127.0.0.1"
port = 5000
def findport(): #find_p2p_port
	global port
	while True:
		try:
			ping = requests.get(f'http://{host}:{port}/get_chain')
		except:
			ping = None
		if ping != None:
			port += 1
			time.sleep(1)
		else:
			break


class Blockchain:

	
	# This function is created
	# to create the very first
	# block and set its hash to "0"
	def __init__(self):
		self.chain = []
		# self.isitfirst()
		if self.chain == []:
			self.create_block(proof=1, previous_hash='0')

	# This function is created
	# to add further blocks
	# into the chain
	def create_block(self, proof, previous_hash):
		block = {'index': len(self.chain) + 1,
				'timestamp': str(datetime.datetime.now()),
				'proof': proof,
				'previous_hash': previous_hash}
		self.chain.append(block)
		return block

	# This function is created
	# to display the previous block
	def print_previous_block(self):
		return self.chain[-1]

	# This is the function for proof of work
	# and used to successfully mine the block
	def proof_of_work(self, previous_proof):
		new_proof = 1
		check_proof = False

		while check_proof is False:
			hash_operation = hashlib.sha256(
				str(new_proof**2 - previous_proof**2).encode()).hexdigest()
			if hash_operation[:4] == '0000':
				check_proof = True
			else:
				new_proof += 1

		return new_proof

	def hash(self, block):
		encoded_block = json.dumps(block, sort_keys=True).encode()
		return hashlib.sha256(encoded_block).hexdigest()

	def chain_valid(self, chain):
		previous_block = chain[0]
		block_index = 1

		while block_index < len(chain):
			block = chain[block_index]
			if block['previous_hash'] != self.hash(previous_block):
				return False

			previous_proof = previous_block['proof']
			proof = block['proof']
			hash_operation = hashlib.sha256(
				str(proof**2 - previous_proof**2).encode()).hexdigest()

			if hash_operation[:5] != '00000':
				return False
			previous_block = block
			block_index += 1

		return True

	def thing1(self):
		return str(self.chain)
		pass

	def isitfirst(self):
		chaindata = None
		try:
			req1 = requests.get('http://127.0.0.1:5000/get_chain')
			print("////////////////")
			print(req1.text)
			obj = json.loads(req1.text)
			for blocky in obj['chain']:
				chaindata = blocky
				print(chaindata)
		except:
			pass
		if chaindata != None:
			self.chain.append(chaindata)



# Creating the Web
# App using flask

app = Flask(__name__)
# Create the object
# of the class blockchain
blockchain = Blockchain()

# Mining a new block


@app.route('/mine_block', methods=['GET'])
def mine_block():
	previous_block = blockchain.print_previous_block()
	previous_proof = previous_block['proof']
	proof = blockchain.proof_of_work(previous_proof)
	previous_hash = blockchain.hash(previous_block)
	block = blockchain.create_block(proof, previous_hash)

	response = {'message': 'A block is MINED',
				'index': block['index'],
				'timestamp': block['timestamp'],
				'proof': block['proof'],
				'previous_hash': block['previous_hash']}

	return jsonify(response), 200

# Display blockchain in json format


@app.route('/get_chain', methods=['GET'])
def display_chain():
	response = {'chain': blockchain.chain,
				'length': len(blockchain.chain)}
	return jsonify(response), 200

# Check validity of blockchain


@app.route('/valid', methods=['GET'])
def valid():
	valid = blockchain.chain_valid(blockchain.chain)

	if valid:
		response = {'message': 'The Blockchain is valid.'}
	else:
		response = {'message': 'The Blockchain is not valid.'}
	return jsonify(response), 200

@app.route('/edit', methods=['POST'])
def edit():
	return jsonify("Hello Flask!"), 200


#Get direct blockchain
@app.route('/blokky', methods=['GET'])
def direct():
	return blockchain.thing1()

print(blockchain.thing1())


"""
Web function, optional
@app.route('/')
@app.route('/index/')
def hello():
    return f'<h1>{blockchain.chain}</h1>'
"""


# Run the flask server locally
host = "127.0.0.1"
port = 5000
#findport()
#app.run(host=host, port=port)




class Peer:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.connections = []

    def connect(self, peer_host, peer_port):
        try:
            connection = self.socket.connect((peer_host, peer_port))
            self.connections.append((peer_host, peer_port))
            print("sdasdask" + str(connection))
            print(f"Connected to {peer_host}:{peer_port}")
        except socket.error as e:
            print(f"Failed to connect to {peer_host}:{peer_port}. Error: {e}")

    def listen(self):
        self.socket.bind((self.host, self.port))
        self.socket.listen(10)
        print(f"Listening for connections on {self.host}:{self.port}")

        while True:
            connection, address = self.socket.accept()
            print(str(connection) + "heeeree" + str(address)) #
            self.connections.append(address)
            print(f"Accepted connection from {address}")
            self.send_data("Thanks for playing") #
            break

    def send_data(self, data):
        for connection in self.connections:
            #print("sjdisaidad" + connection) #
            try:
                self.socket.send(data.encode())
            except socket.error as e:
                print(f"Failed to send data. Error: {e}")

    def start(self):
        listen_thread = threading.Thread(target=self.listen)
        listen_thread.start()

    def read(self):
        try:
            # Should be ready to read
            data = self.sock.recv(4096)
            print(data)
        except BlockingIOError:
            # Resource temporarily unavailable (errno EWOULDBLOCK)
            pass

    def recv(self):
    	while True:
            data = self.socket.recv(1024).decode()
            if not data:
                sys.exit(0)
            print(data)


lcpeer = Peer(host, port)
lcpeer.connect("127.0.0.1", 5000)
print(lcpeer.socket.recv(1024).decode())
threading.Thread(target=lcpeer.recv).start()
print(f"/////////////////\n{lcpeer.connections}")
sleep(5)
lcpeer.send_data("boop!")