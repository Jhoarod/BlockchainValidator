from blockchain import Blockchain

class Coordinator:
    def __init__(self, blockchain):
        self.blockchain = blockchain

    def validarTx(self, dir1, dir2, monto):
        # Validar que dir1 tenga suficientes fondos
        if self.blockchain.consultar(dir1) >= monto:
            return True
        return False

    def registrarTx(self, dir1, dir2, monto):
        if self.validarTx(dir1, dir2, monto):
            return self.blockchain.registrarTx(dir1, dir2, monto)
        return "Transacción no válida"
