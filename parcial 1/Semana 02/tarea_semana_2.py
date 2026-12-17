class CuentaBancaria:
    """Representa una cuenta bancaria."""

    def __init__(self, titular, numero_cuenta, saldo_inicial):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    def depositar(self, monto):
        """Agrega dinero a la cuenta."""
        if monto <= 0:
            print("El monto a depositar debe ser positivo.")
            return

        self.saldo += monto
        print(f"Depósito realizado: ${monto}")

    def retirar(self, monto):
        """Retira dinero si hay saldo suficiente."""
        if monto <= 0:
            print("El monto a retirar debe ser positivo.")
        elif monto > self.saldo:
            print("Fondos insuficientes.")
        else:
            self.saldo -= monto
            print(f"Retiro realizado: ${monto}")

    def mostrar_saldo(self):
        print(f"Titular: {self.titular}")
        print(f"Número de cuenta: {self.numero_cuenta}")
        print(f"Saldo: ${self.saldo}")


if __name__ == "__main__":
    cuenta = CuentaBancaria("Leydi Briones", "123456789", 1000)
    cuenta.mostrar_saldo()
    cuenta.depositar(500)
    cuenta.retirar(200)
    cuenta.retirar(2000)
    cuenta.mostrar_saldo()
