import csv
from imovel import Imovel
from contrato import Contrato

print("=== Sistema de Orçamento Imobiliário ===")

# Tipo de imóvel
print("\nTipos de imóvel:")
print("1 - Apartamento")
print("2 - Casa")
print("3 - Estúdio")

opcao = int(input("Escolha o tipo de imóvel: "))

if opcao == 1:
    tipo = "apartamento"
elif opcao == 2:
    tipo = "casa"
elif opcao == 3:
    tipo = "estudio"
else:
    print("Opção inválida")
    exit()

# Quantidade de quartos
if tipo != "estudio":
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
else:
    quartos = 0

# Vagas
vagas = int(input("Quantidade de vagas: "))

# Crianças (somente apartamento)
tem_criancas = False
if tipo == "apartamento":
    resposta = input("Possui crianças? (s/n): ").lower()
    tem_criancas = resposta == "s"

# Criando o imóvel
imovel = Imovel(tipo, quartos, vagas, tem_criancas)
valor_aluguel = imovel.calcular_aluguel()

# Contrato
parcelas = int(input("Quantidade de parcelas do contrato (1 a 5): "))
contrato = Contrato(2000, parcelas)
valor_parcela = contrato.calcular_parcela()

# Resultado
print("\n=== ORÇAMENTO FINAL ===")
print(f"Valor do aluguel mensal: R$ {valor_aluguel:.2f}")
print(f"Contrato: R$ 2000,00 em {parcelas}x de R$ {valor_parcela:.2f}")

# Gerar arquivo CSV com 12 parcelas do aluguel
with open("orcamento.csv", mode="w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["Mes", "Valor"])

    for mes in range(1, 13):
        escritor.writerow([mes, f"{valor_aluguel:.2f}"])

print("\nArquivo 'orcamento.csv' gerado com sucesso!")
