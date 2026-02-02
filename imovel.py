class Imovel:
    def __init__(self, tipo, quartos, vagas, tem_criancas=False):
        self.tipo = tipo
        self.quartos = quartos
        self.vagas = vagas
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        valor = 0

        if self.tipo == "apartamento":
            valor = 700

            if self.quartos == 2:
                valor += 200

            if self.vagas > 0:
                valor += 300

            if not self.tem_criancas:
                valor *= 0.95

        elif self.tipo == "casa":
            valor = 900

            if self.quartos == 2:
                valor += 250

            if self.vagas > 0:
                valor += 300

        elif self.tipo == "estudio":
            valor = 1200

            if self.vagas >= 2:
                valor += 250
                vagas_extras = self.vagas - 2
                if vagas_extras > 0:
                    valor += vagas_extras * 60

        return valor
