import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# ============================
# 1. Ler dataset com alerta
# ============================

df = pd.read_csv("dataset_com_alerta.csv")

df['data'] = pd.to_datetime(df['data'])

# Ordenar corretamente
df = df.sort_values(['cnes', 'data'])


# ============================
# 2. Criar variável risco amanhã
# ============================

df['risco_amanha'] = df.groupby('cnes')['risco_binario'].shift(-1)

# Remover últimas datas sem amanhã
df = df.dropna(subset=['risco_amanha'])

df['risco_amanha'] = df['risco_amanha'].astype(int)


print("\nBase com variável alvo:")
print(df[['cnes','data','risco_binario','risco_amanha']].head())


# ============================
# 3. Criar variáveis explicativas
# ============================

df['dia_semana'] = df['data'].dt.dayofweek
df['mes'] = df['data'].dt.month

X = df[['taxa_ocupacao', 'dia_semana', 'mes']]
y = df['risco_amanha']


# ============================
# 4. Dividir treino e teste
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)


# ============================
# 5. Treinar modelo
# ============================

modelo = RandomForestClassifier(n_estimators=100, random_state=42)
modelo.fit(X_train, y_train)


# ============================
# 6. Gerar previsões completas
# ============================

df['probabilidade_risco'] = modelo.predict_proba(X)[:, 1]
df['risco_previsto'] = modelo.predict(X)

# ============================
# 7. Criar dataset dashboard
# ============================

df_dashboard = df[['cnes',
                   'data',
                   'taxa_ocupacao',
                   'risco_amanha',
                   'risco_previsto',
                   'probabilidade_risco']]

df_dashboard.rename(columns={
    'risco_amanha': 'risco_real'
}, inplace=True)

df_dashboard.to_csv("dataset_dashboard.csv", index=False)

print("\nArquivo dataset_dashboard.csv criado com sucesso.")

