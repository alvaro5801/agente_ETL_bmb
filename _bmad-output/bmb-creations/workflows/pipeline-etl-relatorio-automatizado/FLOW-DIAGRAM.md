# 🔄 Diagrama de Fluxo Visual - Pipeline ETL

## 📊 Visão Geral do Processo

```
┌─────────────────────────────────────────────────────────────────────┐
│                    USUÁRIO ATIVA O AGENTE                           │
│                                                                      │
│  @_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md      │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      MENU DO AGENTE DATAFORGE                       │
│                                                                      │
│  [PW] 🔄 Pipeline de ETL e Relatório Automatizado                   │
│  [AE] Analisar estrutura dos dados                                  │
│  [CP] Criar pipeline ETL completo                                   │
│  [GR] Gerar relatório analítico em PDF                              │
│  [AC] Análise customizada                                           │
│  [EP] Executar pipeline end-to-end                                  │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             │ Usuário escolhe: PW
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│              WORKFLOW: PIPELINE ETL AUTOMATIZADO                    │
│                                                                      │
│  Arquivo: workflow.md                                               │
│  Status: CARREGADO E EXECUTANDO                                     │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             │
                             ▼
╔═════════════════════════════════════════════════════════════════════╗
║                    ETAPA 1: ANÁLISE DE ESTRUTURA                    ║
║                         (Reconhecimento)                            ║
╚═════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────┐
│  📁 Action 1: Listar arquivos CSV                                   │
│                                                                      │
│  Input:  dados/brutos/                                              │
│  Output: Lista de arquivos CSV encontrados                          │
│                                                                      │
│  Exemplo:                                                           │
│  ✅ olist_customers_dataset.csv                                     │
│  ✅ olist_orders_dataset.csv                                        │
│  ✅ olist_products_dataset.csv                                      │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│  📊 Action 2: Analisar schema (apenas cabeçalhos)                   │
│                                                                      │
│  Método: pandas.read_csv(nrows=10)                                  │
│  Constraint: NÃO carregar dataset completo                          │
│                                                                      │
│  Para cada CSV:                                                     │
│  - Extrair nomes das colunas                                        │
│  - Identificar tipos de dados (dtypes)                              │
│  - Contar registros (se disponível)                                 │
│                                                                      │
│  Exemplo de saída:                                                  │
│  olist_customers_dataset.csv:                                       │
│    - customer_id (object)                                           │
│    - customer_unique_id (object)                                    │
│    - customer_zip_code_prefix (int64)                               │
│    - customer_city (object)                                         │
│    - customer_state (object)                                        │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│  ❓ Action 3: Perguntar ao usuário                                  │
│                                                                      │
│  Apresentar resumo estruturado:                                     │
│  - Lista de arquivos encontrados                                    │
│  - Schema de cada arquivo                                           │
│                                                                      │
│  Pergunta: "Qual análise ou KPI você deseja calcular?"             │
│                                                                      │
│  Aguardar resposta do usuário...                                    │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             │ Usuário responde
                             ▼
╔═════════════════════════════════════════════════════════════════════╗
║              ETAPA 2: DESENVOLVIMENTO DO SCRIPT                     ║
║                         (Codificação)                               ║
╚═════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────┐
│  💻 Action 1: Criar estrutura do script                             │
│                                                                      │
│  Arquivo: scripts/gerar_relatorio.py                                │
│                                                                      │
│  Estrutura base:                                                    │
│  ┌─────────────────────────────────────────────────────────┐       │
│  │ # Imports                                                │       │
│  │ import pandas as pd                                      │       │
│  │ import matplotlib.pyplot as plt                          │       │
│  │ from fpdf import FPDF                                    │       │
│  │                                                          │       │
│  │ # Configurações                                          │       │
│  │ PASTA_BRUTOS = 'dados/brutos'                            │       │
│  │ PASTA_PROCESSADOS = 'dados/processados'                  │       │
│  │                                                          │       │
│  │ # Funções                                                │       │
│  │ def extrair_dados(): ...                                 │       │
│  │ def transformar_dados(df): ...                           │       │
│  │ def calcular_kpis(df): ...                               │       │
│  │ def gerar_visualizacoes(df, kpis): ...                   │       │
│  │ def gerar_pdf(kpis, graficos): ...                       │       │
│  │                                                          │       │
│  │ # Pipeline Principal                                     │       │
│  │ def main(): ...                                          │       │
│  │                                                          │       │
│  │ if __name__ == "__main__":                               │       │
│  │     main()                                               │       │
│  └─────────────────────────────────────────────────────────┘       │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│  ⚙️ Action 2: Implementar funções baseadas nos requisitos          │
│                                                                      │
│  Baseado na resposta do usuário, implementar:                       │
│                                                                      │
│  1️⃣ extrair_dados():                                                │
│     - Ler CSVs necessários                                          │
│     - Fazer joins se necessário                                     │
│     - Retornar DataFrame consolidado                                │
│                                                                      │
│  2️⃣ transformar_dados(df):                                          │
│     - Limpar dados (NaN, duplicatas)                                │
│     - Converter tipos                                               │
│     - Criar colunas derivadas                                       │
│     - Retornar DataFrame limpo                                      │
│                                                                      │
│  3️⃣ calcular_kpis(df):                                              │
│     - Calcular métricas solicitadas                                 │
│     - Usar APENAS Pandas (precisão matemática)                      │
│     - Retornar dicionário de KPIs                                   │
│                                                                      │
│  4️⃣ gerar_visualizacoes(df, kpis):                                  │
│     - Criar gráficos com Matplotlib                                 │
│     - Salvar em dados/processados/                                  │
│     - Retornar lista de caminhos dos gráficos                       │
│                                                                      │
│  5️⃣ gerar_pdf(kpis, graficos):                                      │
│     - Criar PDF com FPDF                                            │
│     - Adicionar título, data, KPIs, gráficos                        │
│     - Salvar em dados/processados/relatorio_analitico.pdf           │
│     - Retornar caminho do PDF                                       │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│  ✅ Action 3: Validar script                                        │
│                                                                      │
│  Verificações:                                                      │
│  ☑️ Código sem erros de sintaxe                                     │
│  ☑️ Todos os imports presentes                                      │
│  ☑️ Estrutura de pastas respeitada                                  │
│  ☑️ Stack correta (Pandas + Matplotlib + FPDF)                      │
│  ☑️ Caminho de saída correto                                        │
│                                                                      │
│  Status: SCRIPT PRONTO PARA EXECUÇÃO                                │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             │
                             ▼
╔═════════════════════════════════════════════════════════════════════╗
║                ETAPA 3: EXECUÇÃO E VALIDAÇÃO                        ║
║                      (Execução)                                     ║
╚═════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────┐
│  ▶️ Action 1: Executar script via terminal                          │
│                                                                      │
│  Comando: python scripts/gerar_relatorio.py                         │
│                                                                      │
│  Saída esperada:                                                    │
│  ┌─────────────────────────────────────────────────────────┐       │
│  │ 🚀 Iniciando Pipeline ETL...                             │       │
│  │ 📥 Extraindo dados...                                    │       │
│  │ 🔄 Transformando dados...                                │       │
│  │ 📊 Calculando KPIs...                                    │       │
│  │ 📈 Gerando visualizações...                              │       │
│  │ 📄 Gerando relatório PDF...                              │       │
│  │ ✅ Pipeline concluído!                                   │       │
│  │ Relatório: dados/processados/relatorio_analitico.pdf     │       │
│  └─────────────────────────────────────────────────────────┘       │
│                                                                      │
│  Monitorar erros e capturar saída...                                │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│  🔍 Action 2: Verificar arquivos gerados                            │
│                                                                      │
│  Validações:                                                        │
│  ☑️ PDF existe em dados/processados/relatorio_analitico.pdf         │
│  ☑️ Tamanho do PDF > 0 bytes                                        │
│  ☑️ Gráficos salvos em dados/processados/                           │
│  ☑️ Dados processados (se aplicável)                                │
│                                                                      │
│  Listar todos os arquivos gerados...                                │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│  📢 Action 3: Reportar ao usuário                                   │
│                                                                      │
│  Relatório de sucesso:                                              │
│  ┌─────────────────────────────────────────────────────────┐       │
│  │ ✅ Pipeline executado com sucesso!                       │       │
│  │                                                          │       │
│  │ 📊 Arquivos gerados:                                     │       │
│  │ - Relatório PDF: dados/processados/relatorio_...pdf     │       │
│  │ - Gráficos: dados/processados/grafico_*.png             │       │
│  │ - Dados processados: dados/processados/*.csv            │       │
│  │                                                          │       │
│  │ 📈 KPIs calculados:                                      │       │
│  │ - [Lista de KPIs com valores precisos]                  │       │
│  │                                                          │       │
│  │ 🎯 Próximos passos:                                      │       │
│  │ - Abrir o PDF para revisar                              │       │
│  │ - Executar novamente: python scripts/gerar_relatorio.py │       │
│  └─────────────────────────────────────────────────────────┘       │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         ✅ WORKFLOW CONCLUÍDO                       │
│                                                                      │
│  Status: SUCESSO                                                    │
│  Relatório: dados/processados/relatorio_analitico.pdf               │
│  Tempo total: [calculado automaticamente]                           │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🔀 Fluxo de Decisão (Error Handling)

```
┌─────────────────────────────────────────────────────────────────────┐
│                      Durante Execução                               │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             ▼
                    ┌────────┴────────┐
                    │  Erro ocorreu?  │
                    └────────┬────────┘
                             │
                ┌────────────┴────────────┐
                │                         │
               SIM                       NÃO
                │                         │
                ▼                         ▼
    ┌─────────────────────┐   ┌─────────────────────┐
    │  Capturar erro      │   │  Continuar para     │
    │  Analisar causa     │   │  próxima etapa      │
    └──────────┬──────────┘   └─────────────────────┘
               │
               ▼
    ┌─────────────────────┐
    │  Tipo de erro?      │
    └──────────┬──────────┘
               │
    ┌──────────┴──────────┬──────────────┬──────────────┐
    │                     │              │              │
    ▼                     ▼              ▼              ▼
FileNotFound         ModuleNotFound  KeyError      ValueError
    │                     │              │              │
    ▼                     ▼              ▼              ▼
Verificar CSV     pip install lib  Verificar schema  Converter tipo
    │                     │              │              │
    └──────────┬──────────┴──────────────┴──────────────┘
               │
               ▼
    ┌─────────────────────┐
    │  Corrigir script    │
    │  em scripts/        │
    └──────────┬──────────┘
               │
               ▼
    ┌─────────────────────┐
    │  Executar novamente │
    └─────────────────────┘
```

---

## 📊 Fluxo de Dados

```
┌─────────────────────────────────────────────────────────────────────┐
│                         FLUXO DE DADOS                              │
└─────────────────────────────────────────────────────────────────────┘

📁 dados/brutos/
│
├─ olist_customers_dataset.csv ────┐
├─ olist_orders_dataset.csv ───────┤
└─ olist_products_dataset.csv ─────┤
                                    │
                                    ▼
                        ┌───────────────────────┐
                        │  extrair_dados()      │
                        │  (Pandas read_csv)    │
                        └───────────┬───────────┘
                                    │
                                    ▼ DataFrame bruto
                        ┌───────────────────────┐
                        │  transformar_dados()  │
                        │  (Limpeza + Joins)    │
                        └───────────┬───────────┘
                                    │
                                    ▼ DataFrame limpo
                        ┌───────────────────────┐
                        │  calcular_kpis()      │
                        │  (Agregações Pandas)  │
                        └───────────┬───────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    │                               │
                    ▼ KPIs                          ▼ DataFrame
        ┌───────────────────────┐      ┌───────────────────────┐
        │  gerar_pdf()          │      │  gerar_visualizacoes()│
        │  (FPDF)               │      │  (Matplotlib)         │
        └───────────┬───────────┘      └───────────┬───────────┘
                    │                               │
                    ▼                               ▼
        📄 relatorio_analitico.pdf      📈 grafico_*.png
                    │                               │
                    └───────────────┬───────────────┘
                                    │
                                    ▼
                        📁 dados/processados/
                        │
                        ├─ relatorio_analitico.pdf
                        ├─ grafico_vendas.png
                        ├─ grafico_evolucao.png
                        └─ dados_limpos.csv
```

---

## 🎯 Estados do Workflow

```
┌─────────────────────────────────────────────────────────────────────┐
│                      ESTADOS DO WORKFLOW                            │
└─────────────────────────────────────────────────────────────────────┘

🟦 IDLE
   └─> Workflow não iniciado
       Aguardando ativação do agente

🟨 LOADING
   └─> Agente ativado
       Menu exibido
       Aguardando escolha do usuário

🟩 STEP_1_RUNNING
   └─> Análise de Estrutura em execução
       Listando CSVs
       Analisando schemas
       Aguardando resposta do usuário

🟩 STEP_2_RUNNING
   └─> Desenvolvimento do Script em execução
       Criando scripts/gerar_relatorio.py
       Implementando funções
       Validando código

🟩 STEP_3_RUNNING
   └─> Execução e Validação em execução
       Executando python scripts/gerar_relatorio.py
       Monitorando saída
       Verificando arquivos gerados

✅ COMPLETED
   └─> Workflow concluído com sucesso
       PDF gerado
       Usuário informado

❌ ERROR
   └─> Erro durante execução
       Capturando erro
       Analisando causa
       Corrigindo script
       Retornando para etapa apropriada
```

---

## 🔄 Ciclo de Vida Completo

```
┌─────────────────────────────────────────────────────────────────────┐
│                    CICLO DE VIDA DO WORKFLOW                        │
└─────────────────────────────────────────────────────────────────────┘

    Início
      │
      ▼
  ┌────────┐
  │ IDLE   │◄─────────────────────────────────────────┐
  └───┬────┘                                           │
      │                                                │
      │ Usuário ativa agente                           │
      ▼                                                │
  ┌────────┐                                           │
  │LOADING │                                           │
  └───┬────┘                                           │
      │                                                │
      │ Usuário escolhe [PW]                           │
      ▼                                                │
  ┌─────────────┐                                      │
  │  STEP 1     │                                      │
  │ Reconhece   │                                      │
  └──────┬──────┘                                      │
         │                                             │
         │ Usuário responde análise                    │
         ▼                                             │
  ┌─────────────┐                                      │
  │  STEP 2     │                                      │
  │ Codifica    │                                      │
  └──────┬──────┘                                      │
         │                                             │
         │ Script criado                               │
         ▼                                             │
  ┌─────────────┐                                      │
  │  STEP 3     │                                      │
  │ Executa     │                                      │
  └──────┬──────┘                                      │
         │                                             │
    ┌────┴────┐                                        │
    │ Sucesso?│                                        │
    └────┬────┘                                        │
         │                                             │
    ┌────┴────┐                                        │
   SIM       NÃO                                       │
    │          │                                       │
    ▼          ▼                                       │
┌─────────┐ ┌─────────┐                               │
│COMPLETED│ │  ERROR  │───────────────────────────────┘
└─────────┘ └─────────┘  (Corrige e retenta)
    │
    │ Usuário pode executar novamente
    ▼
  python scripts/gerar_relatorio.py
```

---

## 📋 Checklist Visual de Execução

```
┌─────────────────────────────────────────────────────────────────────┐
│                   CHECKLIST DE EXECUÇÃO                             │
└─────────────────────────────────────────────────────────────────────┘

ETAPA 1: ANÁLISE DE ESTRUTURA
  ☐ Listar arquivos CSV em dados/brutos/
  ☐ Ler primeiras 10 linhas de cada CSV
  ☐ Extrair schema (colunas + tipos)
  ☐ Apresentar resumo ao usuário
  ☐ Receber requisitos de análise
  ☐ ✅ ETAPA 1 COMPLETA

ETAPA 2: DESENVOLVIMENTO DO SCRIPT
  ☐ Criar arquivo scripts/gerar_relatorio.py
  ☐ Adicionar imports (pandas, matplotlib, fpdf)
  ☐ Implementar extrair_dados()
  ☐ Implementar transformar_dados()
  ☐ Implementar calcular_kpis()
  ☐ Implementar gerar_visualizacoes()
  ☐ Implementar gerar_pdf()
  ☐ Implementar main()
  ☐ Validar sintaxe
  ☐ Verificar imports
  ☐ ✅ ETAPA 2 COMPLETA

ETAPA 3: EXECUÇÃO E VALIDAÇÃO
  ☐ Executar: python scripts/gerar_relatorio.py
  ☐ Monitorar saída do terminal
  ☐ Verificar existência do PDF
  ☐ Validar tamanho do PDF > 0
  ☐ Listar arquivos gerados
  ☐ Reportar KPIs ao usuário
  ☐ Informar caminho do relatório
  ☐ ✅ ETAPA 3 COMPLETA

WORKFLOW COMPLETO
  ☐ Todas as 3 etapas concluídas
  ☐ PDF gerado com sucesso
  ☐ Usuário informado
  ☐ ✅ WORKFLOW CONCLUÍDO
```

---

## 🎨 Legenda de Símbolos

```
📁 = Pasta/Diretório
📄 = Arquivo
📊 = Dados/Schema
📈 = Gráfico/Visualização
💻 = Código/Script
▶️ = Execução
✅ = Sucesso/Completo
❌ = Erro/Falha
⚠️ = Aviso/Atenção
🔍 = Análise/Verificação
🔄 = Processamento/Transformação
📢 = Comunicação/Relatório
🎯 = Objetivo/Meta
⚙️ = Configuração/Setup
🚀 = Início/Lançamento
🟦 = Estado Idle
🟨 = Estado Loading
🟩 = Estado Running
```

---

**Criado por**: Wendy (Workflow Building Master) 🔄  
**Data**: 2026-01-04  
**Versão**: 1.0.0

