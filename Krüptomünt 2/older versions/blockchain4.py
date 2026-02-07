import hashlib
import random


def gen_number(numberootlength, poweroften):
    """
    arvu tekitamine, "numberoot" on arvu tüvi
    """
    lowerlimit = int((10 ** (numberootlength - 1)))
    upperlimit = (int((10 ** int(numberootlength)) - 1))
    numberoot = random.randint(lowerlimit, upperlimit)
    number = round(numberoot * (10 ** poweroften), 1)
    return number


def gen_tr_action():
    names = ['Alpha', 'Bravo', 'Charlie', 'Delta', 'Echo', 'Foxtrot', 'Golf', 'Hotel', 'India', 'Juliett', 'Kilo', 'Lima', 'Mike', 'November', 'Oscar', 'Papa', 'Quebec', 'Romeo', 'Sierra', 'Tango', 'Uniform', 'Victor', 'Whiskey', 'X-ray', 'Yankee', 'Zulu']
    name1 = random.choice(names)
    name2 = random.choice(names)
    transaction = f"{name1} sends {name2} {gen_number(random.randint(2, 3), -1)} PearlCoin"
    return transaction
    pass


class PearlBlock:

    def __init__(self, previous_block_hash, transaction_list) -> None:

        self.previous_block_hash = previous_block_hash
        self.transaction_list = transaction_list

        self.block_data = f"{' - '.join(transaction_list)} - {previous_block_hash}"
        self.block_hash = hashlib.sha256(self.block_data.encode()).hexdigest()


class Blockchain:
    def __init__(self):
        self.chain = []
        self.generate_genesis_block()

    def generate_genesis_block(self):
        self.chain.append(PearlBlock("0", ['Genesis Block']))

    def create_block_from_transaction(self, transaction_list):
        previous_block_hash = self.last_block.block_hash
        self.chain.append(PearlBlock(previous_block_hash, transaction_list))

    def display_chain(self):
        for i in range(len(self.chain)):
            print(f"\nData {i + 1}: {self.chain[i].block_data}")
            print(f"Hash {i + 1}: {self.chain[i].block_hash}")

    #minu funky!!!
    def file_the_chain(self):
        with open("transactions1.txt", "at") as f:
            for i in range(len(self.chain)):
                f.write(f"\nData {i + 1}: {self.chain[i].block_data}" + "\n")
                f.write(f"Hash {i + 1}: {self.chain[i].block_hash}" + "\n")

    @property
    def last_block(self):
        return self.chain[-1]


t1 = "George sends 3.1 GC to Joe"
t2 = "Joe sends 2.5 GC to Adam"
t3 = "Adam sends 1.2 GC to Bob"
t4 = "Bob sends 0.5 GC to Charlie"
t5 = "Charlie sends 0.2 GC to David"
t6 = "David sends 0.1 GC to Eric"

myblockchain = Blockchain()

#myblockchain.create_block_from_transaction([t1, t2])
#myblockchain.create_block_from_transaction([t3, t4])
#myblockchain.create_block_from_transaction([t5, t6])

length = int(input("Insert length\n"))
width = int(input("Insert width\n"))

dcount = 2
for x in range(0, length):
    list1 = []
    #list1 = [f"Data {dcount}\n"]
    for y in range(0, width):
        tr1 = gen_tr_action()
        list1.append(tr1)
        #list1.append("\n")
    #list1.append("\n") 
    #f.write(" - ".join(list1))
    myblockchain.create_block_from_transaction(list1)
    dcount += 1

myblockchain.display_chain()
myblockchain.file_the_chain()