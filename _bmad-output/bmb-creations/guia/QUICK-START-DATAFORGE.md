# 🚀 Guia Rápido: DataForge + Pipeline de ETL

## ⚡ Início Rápido (30 segundos)

### 1️⃣ Ative o Agente DataForge

```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```

### 2️⃣ Execute o Workflow Completo

No menu do agente, digite: `PW` ou `1`

### 3️⃣ Pronto! 🎉

O agente irá:
- ✅ Analisar seus dados em `dados/brutos/`
- ✅ Criar o script Python completo
- ✅ Executar e gerar o relatório PDF

---

## 📋 Menu do Agente DataForge

Quando você ativar o agente, verá este menu:

```
[PW] 🔄 Pipeline de ETL e Relatório Automatizado (Workflow Completo)
[AE] Analisar estrutura dos dados (schema, colunas, tipos)
[CP] Criar pipeline ETL completo (limpeza + transformação + análise)
[GR] Gerar relatório analítico em PDF com KPIs e visualizações
[AC] Análise customizada (descreva o que precisa)
[EP] Executar pipeline end-to-end completo
[MH] Redisplay Menu Help
[CH] Chat com o Agente sobre qualquer coisa
[DA] Dismiss Agent
```

### 🎯 Opções Principais

| Opção | Quando Usar | O que Faz |
|-------|-------------|-----------|
| **[PW]** | **Primeira vez ou processo completo** | Executa o workflow guiado completo (recomendado) |
| [AE] | Só quer ver a estrutura dos dados | Analisa schema sem processar |
| [CP] | Quer criar um pipeline customizado | Cria pipeline ETL do zero |
| [GR] | Já tem dados processados | Gera apenas o relatório PDF |
| [AC] | Análise muito específica | Análise totalmente customizada |
| [EP] | Re-executar pipeline existente | Executa pipeline já criado |

---

## 🔄 O que o Workflow [PW] Faz?

### Etapa 1: Reconhecimento 🔍
```
📁 Analisando dados/brutos/...
✅ Encontrados: olist_customers_dataset.csv, olist_orders_dataset.csv
📊 Schema identificado:
   - olist_customers_dataset.csv: 5 colunas (customer_id, customer_unique_id, ...)
   - olist_orders_dataset.csv: 8 colunas (order_id, customer_id, ...)

❓ Qual análise você deseja realizar?
```

### Etapa 2: Codificação 💻
```
📝 Criando scripts/gerar_relatorio.py...
✅ Script criado com:
   - Função de extração de dados
   - Função de transformação
   - Cálculo de KPIs
   - Geração de gráficos
   - Geração de PDF
```

### Etapa 3: Execução ▶️
```
🚀 Executando: python scripts/gerar_relatorio.py
📥 Extraindo dados...
🔄 Transformando dados...
📊 Calculando KPIs...
📈 Gerando visualizações...
📄 Gerando relatório PDF...
✅ Concluído! Relatório: dados/processados/relatorio_analitico.pdf
```

---

## 📁 Estrutura de Pastas Necessária

Certifique-se de ter esta estrutura:

```
seu-projeto/
├── dados/
│   ├── brutos/              ← Coloque seus CSVs aqui
│   │   ├── arquivo1.csv
│   │   └── arquivo2.csv
│   └── processados/         ← Relatórios serão salvos aqui
│
└── scripts/                 ← Scripts Python serão criados aqui
    └── gerar_relatorio.py   ← Criado automaticamente
```

---

## 🛠️ Instalação de Dependências

Se ainda não instalou as bibliotecas Python:

```bash
pip install pandas matplotlib fpdf
```

---

## 💡 Exemplos de Uso

### Exemplo 1: Análise de Vendas
```
Você: @engenheiro-dados-senior.agent.md
DataForge: [Menu exibido]
Você: PW
DataForge: Qual análise você deseja realizar?
Você: Quero analisar o total de vendas por mês e o ticket médio
DataForge: [Cria script, executa, gera PDF]
```

### Exemplo 2: Análise de Clientes
```
Você: @engenheiro-dados-senior.agent.md
DataForge: [Menu exibido]
Você: 1  (ou PW)
DataForge: Qual análise você deseja realizar?
Você: Análise de distribuição geográfica de clientes e taxa de retenção
DataForge: [Cria script, executa, gera PDF]
```

### Exemplo 3: Apenas Ver Estrutura
```
Você: @engenheiro-dados-senior.agent.md
DataForge: [Menu exibido]
Você: AE
DataForge: [Mostra schema dos CSVs sem processar]
```

---

## ⚠️ Regras Importantes

### ✅ O Agente VAI:
- Escrever código Python executável
- Usar Pandas para todos os cálculos
- Executar o código automaticamente
- Gerar relatório PDF profissional
- Salvar tudo nas pastas corretas

### ❌ O Agente NÃO VAI:
- Carregar dados completos na memória do chat
- "Adivinhar" resultados sem calcular
- Criar código com erros de sintaxe
- Processar dados fora da estrutura de pastas

---

## 🎯 Dicas Pro

### 1. Seja Específico na Análise
❌ Ruim: "Analise os dados"  
✅ Bom: "Calcule o total de vendas por categoria e mostre a evolução mensal"

### 2. Confie no Processo
O workflow foi desenhado para ser seguro e eficiente. Deixe o agente seguir as etapas.

### 3. Re-execute Facilmente
Depois que o script está criado, você pode executar novamente:
```bash
python scripts/gerar_relatorio.py
```

### 4. Customize Depois
O script gerado é seu! Você pode editar `scripts/gerar_relatorio.py` manualmente depois.

---

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'pandas'"
**Solução**: Instale as dependências
```bash
pip install pandas matplotlib fpdf
```

### Erro: "FileNotFoundError: dados/brutos/arquivo.csv"
**Solução**: Verifique se seus CSVs estão em `dados/brutos/`

### Erro: "No such file or directory: 'scripts/'"
**Solução**: Crie a pasta
```bash
mkdir scripts
mkdir -p dados/brutos dados/processados
```

### O PDF está vazio
**Solução**: Execute o agente novamente com [PW] - ele vai corrigir o script

---

## 📞 Precisa de Ajuda?

### Chat Livre com o Agente
```
Você: @engenheiro-dados-senior.agent.md
DataForge: [Menu exibido]
Você: CH
DataForge: Olá! Como posso ajudar?
Você: [Faça sua pergunta]
```

### Redisplay Menu
Se perdeu o menu:
```
Você: MH
DataForge: [Exibe menu novamente]
```

### Sair do Agente
```
Você: DA
DataForge: [Encerra sessão]
```

---

## 🎓 Próximos Passos

1. ✅ Ative o agente: `@engenheiro-dados-senior.agent.md`
2. ✅ Execute o workflow: `PW`
3. ✅ Descreva sua análise
4. ✅ Aguarde o relatório PDF
5. ✅ Abra `dados/processados/relatorio_analitico.pdf`

---

## 📚 Documentação Completa

- **Workflow Completo**: `_bmad-output/bmb-creations/workflows/pipeline-etl-relatorio-automatizado/workflow.md`
- **README do Workflow**: `_bmad-output/bmb-creations/workflows/pipeline-etl-relatorio-automatizado/README.md`
- **Agente (YAML)**: `_bmad-output/bmb-creations/engenheiro-dados-senior.agent.yaml`
- **Agente (MD)**: `_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md`

---

**Criado por**: Wendy (Workflow Building Master) 🔄  
**Versão**: 1.0.0  
**Data**: 2026-01-04  
**Status**: ✅ Pronto para uso

---

## 🌟 Feedback

Este workflow foi criado especificamente para você, Tiago! Se tiver sugestões de melhorias, basta ativar o Workflow Builder novamente:

```
@_bmad/bmb/agents/workflow-builder.md
```

