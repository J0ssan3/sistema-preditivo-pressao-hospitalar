import pandas as pd

# Ler arquivo CSV
df_ocup = pd.read_csv("esus-vepi.LeitoOcupacao_2022.csv")

print("Dataset original:")
print(df_ocup.head())

# Converter data
df_ocup['dataNotificacao'] = pd.to_datetime(df_ocup['dataNotificacao'])

# Criar coluna data simples
df_ocup['data'] = df_ocup['dataNotificacao'].dt.date

# Criar ocupação total
df_ocup['ocupacao_total'] = (
    df_ocup['ocupacaoHospitalarCli'] +
    df_ocup['ocupacaoHospitalarUti']
)

# Agrupar por hospital e dia
df_ocup_final = df_ocup.groupby(
    ['cnes', 'data']
)['ocupacao_total'].sum().reset_index()

print("\nDataset tratado:")
print(df_ocup_final.head())

# Salvar novo dataset
df_ocup_final.to_csv("ocupacao_diaria_tratada.csv", index=False)

print("\nArquivo salvo com sucesso!")