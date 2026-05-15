import pandas as pd 

df_custos = pd.read_csv('planilha_de_custos.csv')
print('\nDados Obtidos:')
print(100 * '-')
#print(df_custos.to_string(index=False))

#CRIANDO UMA NOVA TABELA
df_custos['Custo Total (R$)'] = (
    df_custos['Preco de Compra (R$)'] 
    + (df_custos['Preco de Compra (R$)'] * (df_custos['Imposto (%)'] / 100 )) 
    + df_custos['Frete (R$)'] 
    + df_custos['Taxa Operacional (R$)']
)


print(df_custos[['Produto', 'Custo Total (R$)']])