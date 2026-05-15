import pandas as pd 

df_eletro = pd.read_excel('vendas_eletronicos.xlsx')

print(df_eletro.head(5))

print('\nMaior valor do faturamento total:')
print(df_eletro.loc[df_eletro['Faturamento Total (R$)'].idxmax(), 'Produto']) #.loc = BUSCA O DADO DA TABELA PELO ÍNDICE, .idmax() = FORNECE O ÍNDICE DO MAIOR VALOR DA COLUNA INFORMADA
print(df_eletro['Faturamento Total (R$)'].max())

print('\nMenor valor do faturamento total:')
print(df_eletro.loc[df_eletro['Faturamento Total (R$)'].idxmin(), 'Produto']) #.loc = BUSCA O DADO DA TABELA PELO ÍNDICE, .idxmin() = FORNECE O ÍNDICE DO MENOR VALOR DA COLUNA INFORMADA
print(df_eletro['Faturamento Total (R$)'].min())

print('\nSoma das Unidades Vendidas:')
print(df_eletro['Unidades Vendidas'].sum())

print('\nPreço médio dos Produtos:')
print(f"{df_eletro['Preço por Unidade (R$)'].mean():.2f}")

print('\nProdutos Acima da Méida:')
media = df_eletro['Faturamento Total (R$)'].mean()
print(df_eletro[df_eletro['Faturamento Total (R$)'] >= media]) #FILTRANDO DATAFRAME
