import pandas as pd

# ============================
# 1. Ler dataset final
# ============================

df = pd.read_csv("dataset_modelagem_final.csv")

print("Dataset carregado:")
print(df.head())


# ============================
# 2. Criar variável de risco
# ============================

# Regra:
# > 0.85 = risco alto
# entre 0.80 e 0.85 = alerta
# < 0.80 = normal

def classificar_risco(taxa):
    if taxa >= 0.90:
        return "CRÍTICO"
    elif taxa >= 0.85:
        return "ALTO"
    elif taxa >= 0.80:
        return "ALERTA"
    else:
        return "NORMAL"

df['nivel_risco'] = df['taxa_ocupacao'].apply(classificar_risco)


# ============================
# 3. Criar variável binária
# ============================

df['risco_binario'] = (df['taxa_ocupacao'] >= 0.85).astype(int)


print("\nCom classificação de risco:")
print(df[['cnes','data','taxa_ocupacao','nivel_risco','risco_binario']].head())


# ============================
# 4. Salvar novo dataset
# ============================

df.to_csv("dataset_com_alerta.csv", index=False)

print("\nArquivo salvo como dataset_com_alerta.csv")

# ============================
# 5. Resumo de risco por hospital
# ============================

resumo = df.groupby('cnes')['risco_binario'].mean().reset_index()

resumo.rename(columns={'risco_binario': 'percentual_dias_em_risco'}, inplace=True)

print("\nPercentual de dias em risco por hospital:")
print(resumo.head())

resumo.to_csv("resumo_risco_hospitais.csv", index=False)

