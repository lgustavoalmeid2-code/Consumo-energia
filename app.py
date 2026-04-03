# Entrada de dados
aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência (em watts): "))
horas_dia = float(input("Digite o uso diário (em horas): "))

# Cálculo do consumo mensal
consumo = (potencia * horas_dia * 30) / 1000

# Exibição do resultado
print("\n--- Resultado ---")
print(f"Aparelho: {aparelho}")
print(f"Consumo estimado: {consumo:.2f} kWh/mês")

preco_kwh = 0.75  # valor exemplo
custo = consumo * preco_kwh

print(f"Custo estimado: R$ {custo:.2f}/mês")