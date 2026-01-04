# 🎯 BMAD BMB Creations

Este diretório contém agentes e workflows criados usando o sistema BMAD BMB (Build My Bot).

## 📁 Estrutura

```
_bmad-output/bmb-creations/
├── README.md                                    ← Você está aqui
├── QUICK-START-DATAFORGE.md                     ← Guia rápido do DataForge
├── WORKFLOW-CREATION-SUMMARY.md                 ← Sumário da criação
│
├── engenheiro-dados-senior.agent.yaml           ← Agente DataForge (YAML)
├── engenheiro-dados-senior.agent.md             ← Agente DataForge (Markdown)
├── agent-plan-engenheiro-dados-senior.md        ← Plano original do agente
│
└── workflows/
    ├── INDEX.md                                 ← Índice de workflows
    └── pipeline-etl-relatorio-automatizado/
        ├── workflow.md                          ← Workflow principal
        ├── README.md                            ← Documentação
        ├── FLOW-DIAGRAM.md                      ← Diagramas visuais
        └── EXAMPLES.md                          ← Exemplos práticos
```

---

## 🤖 Agentes Disponíveis

### DataForge - Engenheiro de Dados Sênior

**Ícone**: 🔧  
**Especialidade**: Pipelines ETL, Análise de Dados, Relatórios PDF

**Como ativar**:
```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```

**Principais funcionalidades**:
- 🔄 Pipeline ETL automatizado completo
- 📊 Análise de estrutura de dados
- 💻 Criação de scripts Python robustos
- 📈 Geração de visualizações (Matplotlib)
- 📄 Relatórios PDF profissionais (FPDF)
- 🎯 Análises customizadas

**Stack tecnológica**:
- Python 3.x
- Pandas (processamento de dados)
- Matplotlib (visualizações)
- FPDF (relatórios PDF)

**Menu do agente**:
- `[PW]` Pipeline de ETL e Relatório Automatizado (Workflow Completo) ⭐
- `[AE]` Analisar estrutura dos dados
- `[CP]` Criar pipeline ETL completo
- `[GR]` Gerar relatório analítico em PDF
- `[AC]` Análise customizada
- `[EP]` Executar pipeline end-to-end

**Documentação**:
- [Guia Rápido](QUICK-START-DATAFORGE.md)
- [Plano do Agente](agent-plan-engenheiro-dados-senior.md)
- [Arquivo YAML](engenheiro-dados-senior.agent.yaml)
- [Arquivo Markdown](engenheiro-dados-senior.agent.md)

---

## 🔄 Workflows Disponíveis

### Pipeline de ETL e Relatório Automatizado

**ID**: `pipeline-etl-relatorio-automatizado`  
**Versão**: 1.0.0  
**Agente vinculado**: DataForge

**Descrição**: Workflow estruturado para análise de dados, desde o reconhecimento da estrutura até a geração do relatório final em PDF.

**Etapas**:
1. **Análise de Estrutura** - Reconhecimento dos dados sem sobrecarregar memória
2. **Desenvolvimento do Script** - Codificação do pipeline ETL completo
3. **Execução e Validação** - Execução e verificação do relatório gerado

**Como usar**:

Opção 1 - Via agente (recomendado):
```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```
Depois digite: `PW`

Opção 2 - Referência direta:
```
@_bmad-output/bmb-creations/workflows/pipeline-etl-relatorio-automatizado/workflow.md
```

**Documentação completa**:
- [Workflow Principal](workflows/pipeline-etl-relatorio-automatizado/workflow.md)
- [README](workflows/pipeline-etl-relatorio-automatizado/README.md)
- [Diagramas de Fluxo](workflows/pipeline-etl-relatorio-automatizado/FLOW-DIAGRAM.md)
- [Exemplos Práticos](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md)

**Características**:
- ✅ Seguro (não sobrecarrega memória)
- ✅ Preciso (cálculos via Pandas)
- ✅ Robusto (código executável na primeira tentativa)
- ✅ Profissional (relatórios PDF de qualidade)
- ✅ Automatizado (processo end-to-end)

---

## 🚀 Início Rápido

### Para começar em 30 segundos:

1. **Ative o agente DataForge**:
   ```
   @_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
   ```

2. **Execute o workflow completo**:
   Digite: `PW` (ou `1`)

3. **Descreva sua análise**:
   Exemplo: "Quero calcular o total de vendas por mês e o ticket médio"

4. **Aguarde o relatório**:
   O agente irá criar o script, executar e gerar o PDF automaticamente

5. **Abra o resultado**:
   `dados/processados/relatorio_analitico.pdf`

**Leia o guia completo**: [QUICK-START-DATAFORGE.md](QUICK-START-DATAFORGE.md)

---

## 📊 Estrutura de Pastas do Projeto

Para usar o DataForge, seu projeto deve ter esta estrutura:

```
seu-projeto/
├── dados/
│   ├── brutos/              ← Coloque seus CSVs aqui
│   │   ├── arquivo1.csv
│   │   └── arquivo2.csv
│   └── processados/         ← Relatórios serão salvos aqui
│
└── scripts/                 ← Scripts Python serão criados aqui
    └── gerar_relatorio.py   ← Criado automaticamente pelo workflow
```

Se as pastas não existirem, crie-as:

```bash
mkdir -p dados/brutos dados/processados scripts
```

---

## 🛠️ Instalação de Dependências

O agente DataForge requer estas bibliotecas Python:

```bash
pip install pandas matplotlib fpdf
```

Ou crie um `requirements.txt`:

```
pandas>=1.5.0
matplotlib>=3.5.0
fpdf>=1.7.2
```

E instale:

```bash
pip install -r requirements.txt
```

---

## 📚 Documentação

### Guias e Tutoriais
- [Guia Rápido do DataForge](QUICK-START-DATAFORGE.md) - Início em 30 segundos
- [Exemplos Práticos](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md) - Casos de uso reais
- [Diagramas de Fluxo](workflows/pipeline-etl-relatorio-automatizado/FLOW-DIAGRAM.md) - Visualização do processo

### Especificações Técnicas
- [Workflow Completo](workflows/pipeline-etl-relatorio-automatizado/workflow.md) - Especificação técnica
- [Agente YAML](engenheiro-dados-senior.agent.yaml) - Definição do agente (formato YAML)
- [Agente Markdown](engenheiro-dados-senior.agent.md) - Definição do agente (formato BMAD)

### Índices
- [Índice de Workflows](workflows/INDEX.md) - Lista de todos os workflows
- [Sumário de Criação](WORKFLOW-CREATION-SUMMARY.md) - Detalhes da implementação

---

## 🎯 Casos de Uso

### 1. Análise de Vendas E-commerce
- Total de vendas por mês
- Ticket médio
- Produtos mais vendidos
- Evolução temporal

**Exemplo**: [Ver exemplo completo](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md#exemplo-1-análise-de-vendas-e-commerce)

### 2. Análise Geográfica de Clientes
- Distribuição por estado/cidade
- Ticket médio por região
- Mapa de calor

**Exemplo**: [Ver exemplo completo](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md#exemplo-2-análise-geográfica-de-clientes)

### 3. Análise de Produtos
- Top produtos por receita/quantidade
- Categorias com melhor performance
- Análise de margem

**Exemplo**: [Ver exemplo completo](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md#exemplo-3-análise-de-produtos)

### 4. Análises Customizadas
- Correlações estatísticas
- Regressões lineares
- Análises temporais complexas

**Exemplo**: [Ver exemplo completo](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md#exemplo-5-análise-customizada)

---

## 💡 Dicas de Uso

### ✅ Boas Práticas

1. **Seja específico na análise**
   - ❌ "Analise os dados"
   - ✅ "Calcule o total de vendas por categoria e mostre a evolução mensal"

2. **Prepare seus dados**
   - Coloque CSVs em `dados/brutos/`
   - Use encoding UTF-8
   - Verifique se não há arquivos corrompidos

3. **Confie no processo**
   - O workflow foi desenhado para ser seguro
   - Deixe o agente seguir as etapas
   - Não interrompa durante a execução

4. **Re-execute facilmente**
   - Depois que o script está criado: `python scripts/gerar_relatorio.py`
   - Ou use a opção `[EP]` do menu do agente

5. **Customize depois**
   - O script gerado é seu!
   - Edite `scripts/gerar_relatorio.py` manualmente se quiser
   - Execute novamente após modificações

### ⚠️ Evite

- ❌ Carregar dados manualmente no chat
- ❌ Pedir para "adivinhar" resultados
- ❌ Interromper o workflow no meio
- ❌ Modificar a estrutura de pastas padrão

---

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError"
**Solução**: Instale as dependências
```bash
pip install pandas matplotlib fpdf
```

### Erro: "FileNotFoundError"
**Solução**: Verifique se os CSVs estão em `dados/brutos/`

### Erro: "No such file or directory: 'scripts/'"
**Solução**: Crie as pastas necessárias
```bash
mkdir -p dados/brutos dados/processados scripts
```

### PDF está vazio
**Solução**: Execute o workflow novamente - o agente vai corrigir

**Mais soluções**: [Guia Rápido - Solução de Problemas](QUICK-START-DATAFORGE.md#-solução-de-problemas)

---

## 🔄 Como Foi Criado

Este agente e workflow foram criados usando o sistema **BMAD BMB** (Build My Bot).

**Ferramentas usadas**:
- `@_bmad/bmb/agents/agent-builder.md` - Para criar o agente DataForge
- `@_bmad/bmb/agents/workflow-builder.md` - Para criar o workflow

**Processo**:
1. Definição da persona e expertise do agente
2. Criação dos prompts e menu
3. Desenvolvimento do workflow estruturado
4. Vinculação do workflow ao agente
5. Documentação completa

**Detalhes completos**: [WORKFLOW-CREATION-SUMMARY.md](WORKFLOW-CREATION-SUMMARY.md)

---

## 📞 Suporte

### Precisa de Ajuda?

**Chat com o agente**:
```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```
Depois digite: `CH` (Chat)

**Redisplay do menu**:
Digite: `MH`

**Criar novo workflow**:
```
@_bmad/bmb/agents/workflow-builder.md
```

**Modificar agente existente**:
```
@_bmad/bmb/agents/agent-builder.md
```

---

## 🌟 Feedback e Melhorias

Este sistema foi criado especificamente para você, **Tiago**!

Se tiver sugestões de melhorias ou novos workflows, ative o Workflow Builder:

```
@_bmad/bmb/agents/workflow-builder.md
```

---

## 📝 Changelog

### Versão 1.0.0 (2026-01-04)

**Criado**:
- ✅ Agente DataForge (Engenheiro de Dados Sênior)
- ✅ Workflow: Pipeline de ETL e Relatório Automatizado
- ✅ Documentação completa
- ✅ Guias e exemplos práticos
- ✅ Diagramas de fluxo visuais

**Características**:
- 3 etapas estruturadas (Análise → Codificação → Execução)
- Vinculação agente ↔ workflow
- Stack: Python + Pandas + Matplotlib + FPDF
- Segurança de memória garantida
- Precisão matemática via Pandas

---

## 📄 Licença

Este conteúdo foi gerado usando o sistema BMAD e está disponível para uso no projeto.

---

## 🎓 Próximos Passos

1. ✅ **Leia o guia rápido**: [QUICK-START-DATAFORGE.md](QUICK-START-DATAFORGE.md)

2. ✅ **Ative o agente**:
   ```
   @_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
   ```

3. ✅ **Execute o workflow**: Digite `PW`

4. ✅ **Explore os exemplos**: [EXAMPLES.md](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md)

5. ✅ **Customize conforme necessário**

---

**Criado por**: Wendy (Workflow Building Master) 🔄  
**Para**: Tiago  
**Data**: 2026-01-04  
**Status**: ✅ Pronto para uso

---

**Boa análise de dados!** 🚀📊

