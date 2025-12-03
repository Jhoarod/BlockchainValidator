from blockchain import Blockchain

class Wallet:
    def __init__(self, blockchain):
        self.blockchain = blockchain

    def consultar(self, dir):
        return self.blockchain.consultar(dir)

    def registrarTx(self, dir1, dir2, monto):
        return self.blockchain.registrarTx(dir1, dir2, monto)
