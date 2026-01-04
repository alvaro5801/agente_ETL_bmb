# 📚 Exemplos Práticos - Pipeline ETL

## 🎯 Casos de Uso Reais

Este documento contém exemplos práticos de como usar o workflow **Pipeline de ETL e Relatório Automatizado** com o agente **DataForge**.

---

## 📊 Exemplo 1: Análise de Vendas E-commerce

### Cenário
Você tem dados de vendas de um e-commerce (Olist) e quer analisar:
- Total de vendas por mês
- Ticket médio
- Produtos mais vendidos
- Evolução temporal

### Dados Disponíveis
```
dados/brutos/
├── olist_orders_dataset.csv
├── olist_order_items_dataset.csv
└── olist_products_dataset.csv
```

### Interação com o Agente

```
👤 Usuário:
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

🤖 DataForge:
Olá, Tiago! Sou o DataForge, Engenheiro de Dados Sênior.

Menu:
[PW] 🔄 Pipeline de ETL e Relatório Automatizado (Workflow Completo)
[AE] Analisar estrutura dos dados (schema, colunas, tipos)
[CP] Criar pipeline ETL completo (limpeza + transformação + análise)
[GR] Gerar relatório analítico em PDF com KPIs e visualizações
[AC] Análise customizada (descreva o que precisa)
[EP] Executar pipeline end-to-end completo
[MH] Redisplay Menu Help
[CH] Chat com o Agente
[DA] Dismiss Agent

👤 Usuário:
PW

🤖 DataForge:
🔍 ETAPA 1: Análise de Estrutura

📁 Analisando dados/brutos/...

✅ Arquivos encontrados:
1. olist_orders_dataset.csv (99,441 registros)
2. olist_order_items_dataset.csv (112,650 registros)
3. olist_products_dataset.csv (32,951 registros)

📊 Schema identificado:

olist_orders_dataset.csv:
  - order_id (object)
  - customer_id (object)
  - order_status (object)
  - order_purchase_timestamp (object)
  - order_approved_at (object)
  - order_delivered_carrier_date (object)
  - order_delivered_customer_date (object)
  - order_estimated_delivery_date (object)

olist_order_items_dataset.csv:
  - order_id (object)
  - order_item_id (int64)
  - product_id (object)
  - seller_id (object)
  - shipping_limit_date (object)
  - price (float64)
  - freight_value (float64)

olist_products_dataset.csv:
  - product_id (object)
  - product_category_name (object)
  - product_name_lenght (float64)
  - product_description_lenght (float64)
  - product_photos_qty (float64)
  - product_weight_g (float64)
  - product_length_cm (float64)
  - product_height_cm (float64)
  - product_width_cm (float64)

❓ Qual análise ou KPI você deseja calcular com esses dados?

👤 Usuário:
Quero analisar:
1. Total de vendas por mês (receita)
2. Ticket médio por pedido
3. Top 10 categorias de produtos mais vendidas
4. Evolução de vendas ao longo do tempo (gráfico de linha)
5. Distribuição de vendas por categoria (gráfico de barras)

🤖 DataForge:
💻 ETAPA 2: Desenvolvimento do Script

📝 Criando scripts/gerar_relatorio.py...

[Agente cria o script completo com todas as funções]

✅ Script criado com sucesso!

Estrutura implementada:
✓ Imports: pandas, matplotlib, fpdf
✓ extrair_dados() - Lê e faz join dos 3 CSVs
✓ transformar_dados() - Limpa dados, converte datas, remove NaN
✓ calcular_kpis() - Calcula os 5 KPIs solicitados
✓ gerar_visualizacoes() - Cria 2 gráficos (linha + barras)
✓ gerar_pdf() - Gera relatório PDF completo
✓ main() - Orquestra todo o pipeline

▶️ ETAPA 3: Execução e Validação

🚀 Executando: python scripts/gerar_relatorio.py

📥 Extraindo dados...
   ✓ Lidos 99,441 pedidos
   ✓ Lidos 112,650 itens
   ✓ Lidos 32,951 produtos
   ✓ Join realizado: 112,650 registros

🔄 Transformando dados...
   ✓ Datas convertidas para datetime
   ✓ Removidos 1,234 registros com NaN
   ✓ Dataset limpo: 111,416 registros

📊 Calculando KPIs...
   ✓ Total de vendas por mês: calculado
   ✓ Ticket médio: R$ 137,75
   ✓ Top 10 categorias: identificadas
   ✓ Evolução temporal: agregada

📈 Gerando visualizações...
   ✓ Gráfico de evolução: dados/processados/grafico_evolucao_vendas.png
   ✓ Gráfico de categorias: dados/processados/grafico_top_categorias.png

📄 Gerando relatório PDF...
   ✓ Cabeçalho adicionado
   ✓ KPIs inseridos
   ✓ Gráficos incorporados
   ✓ Rodapé adicionado

✅ Pipeline concluído com sucesso!

📊 Arquivos gerados:
- Relatório PDF: dados/processados/relatorio_analitico.pdf
- Gráfico 1: dados/processados/grafico_evolucao_vendas.png
- Gráfico 2: dados/processados/grafico_top_categorias.png
- Dados limpos: dados/processados/dados_vendas_limpos.csv

📈 KPIs calculados:
- Receita total: R$ 15.435.783,52
- Ticket médio: R$ 137,75
- Total de pedidos: 112,650
- Período analisado: 2016-09 a 2018-10
- Top categoria: cama_mesa_banho (R$ 1.234.567,89)

🎯 Próximos passos:
- Abrir o PDF: dados/processados/relatorio_analitico.pdf
- Executar novamente: python scripts/gerar_relatorio.py
```

### Resultado Final

**Relatório PDF gerado contém:**
- Título: "Análise de Vendas E-commerce"
- Data de geração
- 5 KPIs principais
- 2 gráficos (evolução + categorias)
- Insights automáticos baseados nos dados

---

## 🌎 Exemplo 2: Análise Geográfica de Clientes

### Cenário
Analisar a distribuição geográfica de clientes para planejar expansão.

### Dados Disponíveis
```
dados/brutos/
├── olist_customers_dataset.csv
└── olist_orders_dataset.csv
```

### Interação com o Agente

```
👤 Usuário:
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

🤖 DataForge:
[Menu exibido]

👤 Usuário:
1  (ou PW)

🤖 DataForge:
[Análise de estrutura...]

❓ Qual análise ou KPI você deseja calcular?

👤 Usuário:
Análise geográfica:
1. Número de clientes por estado
2. Número de pedidos por estado
3. Ticket médio por estado
4. Top 10 cidades com mais clientes
5. Mapa de calor (gráfico de barras horizontais por estado)

🤖 DataForge:
[Cria script, executa, gera PDF]

✅ Pipeline concluído!

📈 KPIs calculados:
- Total de clientes: 99,441
- Estados atendidos: 27
- Top estado: SP (41,746 clientes - 42%)
- Cidade com mais clientes: São Paulo (15,540)
- Ticket médio nacional: R$ 137,75
- Maior ticket médio: DF (R$ 156,23)
```

---

## 📦 Exemplo 3: Análise de Produtos

### Cenário
Entender quais produtos têm melhor performance.

### Interação

```
👤 Usuário:
PW

🤖 DataForge:
[Análise de estrutura...]

👤 Usuário:
Quero analisar:
1. Top 20 produtos mais vendidos (quantidade)
2. Top 20 produtos por receita
3. Produtos com maior margem (preço - frete)
4. Categorias com maior ticket médio
5. Gráfico de dispersão: preço vs quantidade vendida

🤖 DataForge:
[Cria script, executa, gera PDF]

✅ Pipeline concluído!

📈 Insights principais:
- Produto mais vendido: [ID] (1,234 unidades)
- Produto com maior receita: [ID] (R$ 45,678,90)
- Categoria com maior ticket: informatica_acessorios (R$ 234,56)
```

---

## 🔄 Exemplo 4: Re-execução do Pipeline

### Cenário
Você já executou o workflow uma vez e quer atualizar o relatório com novos dados.

### Método 1: Via Agente

```
👤 Usuário:
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

🤖 DataForge:
[Menu exibido]

👤 Usuário:
EP  (Executar Pipeline)

🤖 DataForge:
▶️ Executando pipeline existente...

🚀 Executando: python scripts/gerar_relatorio.py

[Pipeline executa novamente com dados atualizados]

✅ Relatório atualizado!
```

### Método 2: Terminal Direto

```bash
# Simplesmente execute o script criado anteriormente
python scripts/gerar_relatorio.py
```

---

## 🎨 Exemplo 5: Análise Customizada

### Cenário
Você quer uma análise muito específica que não se encaixa nos exemplos anteriores.

### Interação

```
👤 Usuário:
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

🤖 DataForge:
[Menu exibido]

👤 Usuário:
AC  (Análise Customizada)

🤖 DataForge:
📋 Análise Customizada

Descreva em detalhes a análise que você precisa:
- Quais dados usar?
- Quais cálculos realizar?
- Quais visualizações gerar?
- Formato de saída desejado?

👤 Usuário:
Quero analisar a correlação entre:
- Peso do produto
- Valor do frete
- Tempo de entrega
- Satisfação do cliente (se disponível)

Gerar:
- Matriz de correlação (heatmap)
- Gráficos de dispersão para cada par de variáveis
- Análise de regressão linear: frete vs peso
- Relatório PDF com insights estatísticos

🤖 DataForge:
💻 Entendido! Vou criar uma análise estatística avançada.

[Cria script customizado com análise de correlação]

✅ Análise customizada concluída!

📊 Resultados:
- Correlação frete vs peso: 0.87 (forte)
- Correlação tempo vs peso: 0.34 (fraca)
- Equação de regressão: frete = 12.34 + 0.056 * peso
- R² = 0.76 (bom ajuste)
```

---

## 🔍 Exemplo 6: Apenas Análise de Estrutura

### Cenário
Você só quer ver a estrutura dos dados sem processar.

### Interação

```
👤 Usuário:
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

🤖 DataForge:
[Menu exibido]

👤 Usuário:
AE  (Analisar Estrutura)

🤖 DataForge:
🔍 Analisando estrutura dos dados...

📁 Arquivos em dados/brutos/:
1. olist_customers_dataset.csv
2. olist_orders_dataset.csv
3. olist_order_items_dataset.csv
4. olist_products_dataset.csv

📊 Schema detalhado:

[Exibe schema completo de cada arquivo]

✅ Análise de estrutura concluída!

Quer processar esses dados? Escolha uma opção:
[CP] Criar pipeline ETL completo
[PW] Pipeline automatizado guiado
[AC] Análise customizada
```

---

## 💬 Exemplo 7: Chat Livre com o Agente

### Cenário
Você tem dúvidas sobre como usar o agente ou quer discutir a análise.

### Interação

```
👤 Usuário:
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

🤖 DataForge:
[Menu exibido]

👤 Usuário:
CH  (Chat)

🤖 DataForge:
💬 Modo Chat ativado!

Pode me perguntar qualquer coisa sobre:
- Análise de dados
- Pandas, Matplotlib, FPDF
- Estrutura do projeto
- Como usar o workflow
- Dúvidas sobre os dados

Como posso ajudar?

👤 Usuário:
Qual a diferença entre [CP] e [PW]?

🤖 DataForge:
Ótima pergunta!

[PW] Pipeline Workflow:
- Processo guiado passo a passo
- Segue as 3 etapas estruturadas
- Recomendado para primeira vez
- Mais seguro e organizado

[CP] Criar Pipeline:
- Mais flexível
- Você tem mais controle
- Pode pular etapas
- Para usuários experientes

Recomendo começar com [PW] para entender o fluxo!

👤 Usuário:
Posso modificar o script depois de gerado?

🤖 DataForge:
Sim, com certeza!

O script em scripts/gerar_relatorio.py é SEU.
Você pode:
✓ Editar manualmente
✓ Adicionar novos KPIs
✓ Mudar visualizações
✓ Customizar o PDF

Depois de modificar, execute:
python scripts/gerar_relatorio.py

Se precisar de ajuda para modificar, me chame novamente!
```

---

## 🐛 Exemplo 8: Tratamento de Erros

### Cenário
Algo deu errado durante a execução.

### Erro: Arquivo CSV não encontrado

```
👤 Usuário:
PW

🤖 DataForge:
[Análise de estrutura...]
[Usuário responde análise...]
[Script criado...]

▶️ Executando: python scripts/gerar_relatorio.py

❌ Erro detectado:
FileNotFoundError: [Errno 2] No such file or directory: 
'dados/brutos/olist_orders_dataset.csv'

🔍 Analisando causa...

Causa: Arquivo CSV não encontrado no caminho esperado.

🔧 Solução:
Verifique se o arquivo existe em dados/brutos/

Arquivos atualmente em dados/brutos/:
- olist_customers_dataset.csv ✓
- olist_products_dataset.csv ✓

Faltando: olist_orders_dataset.csv

Por favor, adicione o arquivo e execute novamente:
[EP] Executar pipeline
```

### Erro: Biblioteca não instalada

```
▶️ Executando: python scripts/gerar_relatorio.py

❌ Erro detectado:
ModuleNotFoundError: No module named 'fpdf'

🔍 Analisando causa...

Causa: Biblioteca FPDF não está instalada.

🔧 Solução automática:
Instalando dependências...

pip install fpdf

✅ FPDF instalado com sucesso!

🔄 Executando novamente...

[Pipeline executa com sucesso]
```

---

## 📋 Template de Requisitos

Use este template ao descrever sua análise:

```
DADOS:
- Arquivos: [lista de CSVs]
- Período: [se aplicável]
- Filtros: [se aplicável]

KPIs DESEJADOS:
1. [KPI 1 - descrição]
2. [KPI 2 - descrição]
3. [KPI 3 - descrição]

VISUALIZAÇÕES:
1. [Tipo de gráfico] - [o que mostrar]
2. [Tipo de gráfico] - [o que mostrar]

FORMATO DE SAÍDA:
- PDF com [seções desejadas]
- Gráficos salvos separadamente? [sim/não]
- Dados processados salvos? [sim/não]

INSIGHTS ESPERADOS:
- [O que você quer descobrir]
```

### Exemplo Preenchido

```
DADOS:
- Arquivos: olist_orders_dataset.csv, olist_order_items_dataset.csv
- Período: 2017-01 a 2018-12
- Filtros: Apenas pedidos com status "delivered"

KPIs DESEJADOS:
1. Receita total por mês
2. Ticket médio mensal
3. Taxa de crescimento mês a mês (%)
4. Número de pedidos por mês

VISUALIZAÇÕES:
1. Gráfico de linha - Evolução da receita
2. Gráfico de barras - Ticket médio por mês
3. Gráfico de linha - Taxa de crescimento

FORMATO DE SAÍDA:
- PDF com seções: Resumo Executivo, KPIs, Gráficos, Conclusões
- Gráficos salvos separadamente: sim
- Dados processados salvos: sim (CSV com dados agregados)

INSIGHTS ESPERADOS:
- Identificar meses de pico de vendas
- Entender sazonalidade
- Calcular crescimento anual
```

---

## 🎓 Dicas para Melhores Resultados

### 1. Seja Específico
❌ "Analise os dados de vendas"
✅ "Calcule a receita total por categoria de produto e mostre a evolução mensal em um gráfico de linha"

### 2. Mencione Filtros
❌ "Análise de clientes"
✅ "Análise de clientes ativos (com pelo menos 1 pedido nos últimos 6 meses)"

### 3. Especifique Visualizações
❌ "Faça gráficos"
✅ "Gráfico de barras horizontais para top 10 produtos e gráfico de pizza para distribuição por categoria"

### 4. Defina Período
❌ "Vendas ao longo do tempo"
✅ "Vendas mensais de janeiro/2017 a dezembro/2018"

### 5. Indique Formato de Saída
❌ "Gere relatório"
✅ "Relatório PDF com 3 seções: Resumo Executivo, Análise Detalhada, Recomendações"

---

## 📚 Recursos Adicionais

### Scripts de Exemplo

Todos os scripts gerados pelo workflow seguem este padrão:

```python
# scripts/gerar_relatorio.py
import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
from datetime import datetime
import os

# Configurações
PASTA_BRUTOS = 'dados/brutos'
PASTA_PROCESSADOS = 'dados/processados'

# [Funções de ETL aqui]

if __name__ == "__main__":
    main()
```

### Documentação Completa

- **Workflow**: `workflow.md`
- **README**: `README.md`
- **Guia Rápido**: `QUICK-START-DATAFORGE.md`
- **Diagramas**: `FLOW-DIAGRAM.md`
- **Este arquivo**: `EXAMPLES.md`

---

**Criado por**: Wendy (Workflow Building Master) 🔄  
**Data**: 2026-01-04  
**Versão**: 1.0.0

---

## 🌟 Próximos Passos

Agora que você viu os exemplos, está pronto para usar o workflow!

```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```

Digite: `PW`

Boa análise! 🚀

