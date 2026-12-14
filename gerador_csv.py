import csv
import random

vendedores = ['João', 'Maria', 'Pedro']
medicamentos = ['Paracetamol', 'Ibuprofeno', 'Aspirina']

with open('vendas.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Data', 'Vendedor', 'Medicamento', 'Quantidade', 'Valor_Unitario', 'Valor_Total'])

    for _ in range(500):
        data = '2024-03-15'
        vendedor = random.choice(vendedores)
        medicamento = random.choice(medicamentos)
        quantidade = random.randint(1, 20)
        valor_unitario = round(random.uniform(2.00, 10.00), 2)
        valor_total = round(quantidade * valor_unitario, 2)

        writer.writerow([data, vendedor, medicamento, quantidade, valor_unitario, valor_total])

print("Arquivo 'vendas.csv' criado com sucesso.")
