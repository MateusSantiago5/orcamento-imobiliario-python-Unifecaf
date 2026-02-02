class Contrato:
    def __init__(self, valor_total=2000, parcelas=1):
        self.valor_total = valor_total
        self.parcelas = parcelas

    def calcular_parcela(self):
        return self.valor_total / self.parcelas