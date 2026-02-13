# 🏥 Sistema Preditivo de Pressão Hospitalar <br> <sub>Monitoramento e Previsão de Risco de Superlotação</sub>

## 📌1. Introdução
A superlotação hospitalar é um dos principais desafios da gestão em saúde pública e suplementar no Brasil. Altos níveis de ocupação impactam diretamente:

- Tempo de espera
- Qualidade assistencial
- Segurança do paciente
- Eficiência operacional
- Custos hospitalares

Este projeto desenvolve um **Sistema Preditivo de Pressão Hospitalar**, utilizando dados públicos do **OpenDataSUS** e do **Cadastro Nacional de Estabelecimentos de Saúde (CNES)**, com o objetivo de:

> 🔎 Monitorar a taxa de ocupação hospitalar
> 🔮 Prever risco de superlotação para o dia seguinte
> 🚨 Classificar níveis de alerta automaticamente

O sistema combina **engenharia de dados, modelagem preditiva e visualização interativa**, resultando em um painel executivo voltado à tomada de decisão.

## 📂 2. Fonte de Dados
Os dados utilizados foram obtidos a partir de bases públicas do Ministério da Saúde:

- OpenDataSUS – Dados de ocupação hospitalar
- CNES – Quantidade de leitos existentes por estabelecimento

As bases foram integradas utilizando o identificador:

- `CNES` (Cadastro Nacional de Estabelecimentos de Saúde)

## 🧱 3. Desenvolvimento do Projeto <br><p>O projeto foi estruturado em quatro grandes etapas:</p>

### 3.1 Construção do Dataset Analítico
**a) Ocupação Diária**

- Conversão da data
- Agregação por hospital e dia
- Criação da variável `ocupacao_total`

**b) Capacidade Instalada**

- Seleção da competência mais recente
- Extração da variável `leitos_existentes`

**c) Merge das Bases**

Integração das bases via `CNES` para obtenção da estrutura final:
| cnes | data | ocupacao_total | leitos_existentes |

**d) Criação da Taxa de Ocupação**

$$
Taxa\ de\ Ocupação = \frac{Ocupação\ Total}{Leitos\ Existentes}
$$

Essa métrica representa a pressão hospitalar real, ajustada pela capacidade estrutural.

### 🚨 3.2 Sistema de Classificação de Risco

Foi criada uma regra de negócio baseada em literatura hospitalar:

| Taxa de Ocupação | Classificação |
|------------------|---------------|
| < 80%            | Normal        |
| 80% – 85%        | Alerta        |
| 85% – 90%        | Alto          |
| ≥ 90%            | Crítico       |

Também foi criada a variável binária:

`risco_binario = 1 se taxa >= 0.85`

Essa variável permitiu transformar o problema em um modelo supervisionado de classificação.

### 🔮 3.3 Modelo Preditivo

Objetivo:

> Prever se o hospital estará em risco (≥ 85%) no dia seguinte.

**Engenharia Temporal**
Foi criada a variável:
`risco_amanha`

Usando:
`df['risco_amanha'] = df.groupby('cnes')['risco_binario'].shift(-1)`

**Variáveis Utilizadas**

- taxa_ocupacao
- dia da semana
- mês

**Modelo Aplicado**

- Random Forest Classifier
- Divisão treino/teste (70/30)

O modelo gera:

- `risco_previsto`
- `probabilidade_risco`

### 📊 3.4 Dashboard Interativo (Streamlit)

Foi desenvolvido um sistema interativo contendo:

**🔹 Indicadores**

- Taxa de ocupação atual
- Probabilidade de risco amanhã
- Alerta automático (verde / amarelo / vermelho)

**🔹 Gráficos**

- Evolução da taxa de ocupação
- Comparação: risco real vs risco previsto

**🔹 Ranking**

- Hospitais com maior probabilidade média de risco

Esse dashboard transforma o modelo em ferramenta operacional de gestão.

## 🧠 4. Resultados Obtidos

O sistema permite:

✔ Monitoramento contínuo da pressão hospitalar
✔ Identificação antecipada de risco de superlotação  
✔ Priorização de hospitais mais críticos  
✔ Apoio à tomada de decisão gerencial

Além disso, o projeto demonstra aplicação prática de:

- Engenharia de dados
- Modelagem preditiva
- Machine Learning
- Análise temporal
- Visualização interativa
- Integração de bases públicas

## 💼 5. Aplicabilidade

O modelo pode ser aplicado em:

- Operadoras de saúde
- Hospitais públicos
- Hospitais privados
- Secretarias estaduais de saúde
- Planejamento de capacidade hospitalar
- Sistemas de Early Warning

## 🎯 6. Conclusão

Este projeto demonstra como dados públicos podem ser transformados em **inteligência operacional para a gestão hospitalar**.

Mais do que uma análise descritiva, foi construído um:

> Sistema Preditivo de Alerta de Superlotação

Com aplicação real, escalável e orientada à tomada de decisão.

A combinação de dados estruturais (capacidade instalada) com dados dinâmicos (ocupação diária) permitiu criar um indicador robusto de pressão hospitalar, além de um modelo capaz de antecipar riscos futuros.

Este projeto representa um caso completo de ciência de dados aplicada à saúde, unindo:

- Rigor técnico
- Estratégia analítica
- Aplicabilidade prática

## 📄 Licença

Este projeto foi desenvolvido por **Jossane Cardoso** e é de propriedade intelectual exclusiva da autora.

Este repositório é disponibilizado **apenas para fins de teste, estudo e avaliação técnica**.

É permitido:

- Visualizar o código
- Executar localmente para fins educacionais
- Utilizar como referência acadêmica (com citação)

Não é permitido:

- Uso comercial
- Redistribuição do código
- Modificação para revenda ou publicação como próprio
- Uso em produtos ou serviços sem autorização formal

Para qualquer outro tipo de utilização, entre em contato com a autora.

© 2025 Jossane Cardoso — Todos os direitos reservados.
