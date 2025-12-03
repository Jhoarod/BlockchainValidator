from coordinator import Coordinator

class Validator:
    def __init__(self, coordinator):
        self.coordinator = coordinator

    def validarTx(self, dir1, dir2, monto):
        return self.coordinator.validarTx(dir1, dir2, monto)
