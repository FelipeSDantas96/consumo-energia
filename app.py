# Programa de calculo de consumo elétrico inteligente
# Autor: Felipe dos Santos Dantas

# Entrada
aparelho = input("Digite o nome do Aparelho: ")
potencia = float(input("Digite a potência do aparelho em Watts (W): "))
horasDia = float(input("Digite o tempo  médio de uso em horas (h) por dia: "))

# Processamento
consumoMensal = (potencia  *  horasDia * 30) / 1000
custoEstimado = consumoMensal * 0.75 # R$ 0,75 por kWh

# Saída
print(f"\nAparelho: {aparelho}")
print(f"Consumo estimado mensal: {consumoMensal:.2f} kWh/mês")
print(f"Custo estimado mensal: R$ {custoEstimado:.2f}")
