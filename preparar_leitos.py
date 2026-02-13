import pandas as pd

# Ler dataset
df_leitos = pd.read_csv("Leitos_2025.csv", encoding="latin1", sep=";")

print("Colunas disponíveis:")
print(df_leitos.columns)

# Padronizar nome
df_leitos.rename(columns={'CNES': 'cnes'}, inplace=True)

# Selecionar apenas o que interessa
df_leitos_final = df_leitos[['cnes', 'LEITOS_EXISTENTES']]

# Renomear coluna
df_leitos_final.rename(columns={
    'LEITOS_EXISTENTES': 'leitos_existentes'
}, inplace=True)

print("\nDataset final de leitos:")
print(df_leitos_final.head())

# Salvar arquivo tratado
df_leitos_final.to_csv("leitos_tratado.csv", index=False)

print("\nArquivo leitos_tratado.csv salvo com sucesso!")
