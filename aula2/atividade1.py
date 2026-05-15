import pandas as pd 

df_vendas = pd.read_excel('vendas_roupas.xlsx')

print('Visão geral dos dados da planilha:')
print('\n',df_vendas.to_string(index=False))

print('\nQuantidade total de peças vendidas:')
print('\n',df_vendas['Unidades Vendidas'].sum())

print('\nMédia dos preços dos produtos:')
print('\n',df_vendas['Preço por Unidade (R$)'].mean(),'R$')

print('\nProduto com maior faturamento:')
print('\n',df_vendas.loc[df_vendas['Faturamento Total (R$)'].idxmax(), 'Produto'])
print(df_vendas['Faturamento Total (R$)'].max(),'R$')

print('\nProduto com menor faturamento:')
print('\n',df_vendas.loc[df_vendas['Faturamento Total (R$)'].idxmin(), 'Produto'])
print(df_vendas['Faturamento Total (R$)'].min(),'R$')

print('\nProdutos com nível de satisfação baixo:')
print('\n',df_vendas.loc[df_vendas['Satisfação'] == 'Baixo',['Código do Produto', 'Produto']].to_string(index=False, header=False)) #.to_string(index=False, header=False) SERVE PARA OCULTAR AS INFORMAÇÕES DO ÍNDICE E O NOME DA COLUNA

print('\nProdutos com faturamento acima da média:')
print('\n',df_vendas.loc[df_vendas['Faturamento Total (R$)'] >= df_vendas['Faturamento Total (R$)'].mean(), ['Código do Produto', 'Produto']].to_string(index=False, header=False)) #.to_string(index=False, header=False) SERVE PARA OCULTAR AS INFORMAÇÕES DO ÍNDICE E O NOME DA COLUNA

