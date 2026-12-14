import pandas as pd

vendas = pd.read_csv('vendas.csv')
analise = "Dados das vendas: \n" + str(vendas.head()) + "\n\n"
estatisticas_descritivas = vendas.describe()

analise += "Estatisticas Descritivas: \n" + str(estatisticas_descritivas) + "\n"
with open('analise_vendas.txt', 'w') as file:
	file.write(analise)
print("Análise salva em 'analise_vendas.txt'.")
