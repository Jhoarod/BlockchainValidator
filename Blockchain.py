class Blockchain:
    def __init__(self):
        self.blocks = []
        self.pending_transactions = []
        self.balance = {}

    def consultar(self, dir):
        return self.balance.get(dir, 0)

    def registrarTx(self, dir1, dir2, monto):
        if self.consultar(dir1) < monto:
            return "Fondos insuficientes"
        self.pending_transactions.append((dir1, dir2, monto))
        self.balance[dir1] -= monto
        self.balance[dir2] = self.balance.get(dir2, 0) + monto
        return "Transacción registrada"

    def crearBloque(self):
        bloque = {
            'transactions': self.pending_transactions,
            'index': len(self.blocks) + 1
        }
        self.blocks.append(bloque)
        self.pending_transactions = []
        return bloque

    def cerrarBloque(self, bloque):
        # Aquí se puede añadir lógica adicional para cerrar el bloque
        return "Bloque cerrado"
