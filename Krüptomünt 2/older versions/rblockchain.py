import hashlib
import tractgen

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
            print(f"Data {i + 1}: {self.chain[i].block_data}")
            print(f"Hash {i + 1}: {self.chain[i].block_hash}\n")

    @property
    def last_block(self):
        return self.chain[-1]


def make_blockchain(n: int):
    myblockchain = Blockchain()
    for x in range(n):
        z = 2
        tr_list = []
        for y in range(z):
            tr_list.append(tractgen.gen_tr_action())
        myblockchain.create_block_from_transaction(tr_list)
    myblockchain.display_chain()

print(make_blockchain(10))