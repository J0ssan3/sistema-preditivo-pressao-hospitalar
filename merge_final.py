import pandas as pd

# ============================
# 1. Ler os dois datasets
# ============================

df_ocup = pd.read_csv("ocupacao_diaria_tratada.csv")
df_leitos = pd.read_csv("leitos_tratado.csv")

print("Ocupação:")
print(df_ocup.head())

print("\nLeitos:")
print(df_leitos.head())


# ============================
# 2. Garantir que cnes é do mesmo tipo
# ============================

df_ocup['cnes'] = df_ocup['cnes'].astype(str)
df_leitos['cnes'] = df_leitos['cnes'].astype(str)


# ============================
# 3. Fazer o merge
# ============================

df_final = df_ocup.merge(
    df_leitos,
    on='cnes',
    how='left'
)

print("\nApós merge:")
print(df_final.head())


# ============================
# 4. Criar taxa de ocupação
# ============================

df_final['taxa_ocupacao'] = (
    df_final['ocupacao_total'] /
    df_final['leitos_existentes']
)

print("\nCom taxa de ocupação:")
print(df_final.head())


# ============================
# 5. Remover possíveis infinitos ou nulos
# ============================

df_final = df_final[df_final['leitos_existentes'] > 0]
df_final = df_final.dropna(subset=['taxa_ocupacao'])


# ============================
# 6. Salvar dataset final
# ============================

df_final.to_csv("dataset_modelagem_final.csv", index=False)

print("\nDataset final salvo como dataset_modelagem_final.csv")
