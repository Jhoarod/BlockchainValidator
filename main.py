from blockchain import Blockchain
from wallet import Wallet
from coordinator import Coordinator
from validator import Validator
from opencloser import OpenCloser

# Crear instancia de la blockchain
blockchain = Blockchain()

# Crear instancias de los componentes
wallet = Wallet(blockchain)
coordinator = Coordinator(blockchain)
validator = Validator(coordinator)
openCloser = OpenCloser(blockchain)

# Inicializar algunos fondos para pruebas
blockchain.balance["dir1"] = 100
blockchain.balance["dir2"] = 50

# Ejemplo de uso
# Consultar fondos
print(wallet.consultar("dir1"))  # Debería mostrar 100

# Registrar transacción válida
print(wallet.registrarTx("dir1", "dir2", 30))  # Debería registrar la transacción

# Registrar transacción inválida (fondos insuficientes)
print(wallet.registrarTx("dir1", "dir2", 80))  # Debería indicar fondos insuficientes

# Crear bloque
bloque = openCloser.crearBloque()
print(bloque)

# Cerrar bloque
print(openCloser.cerrarBloque(bloque))
