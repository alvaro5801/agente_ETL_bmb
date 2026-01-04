# Pipeline de ETL e Relatório Automatizado

## 📋 Visão Geral

Este workflow foi criado para guiar o agente **DataForge** (Engenheiro de Dados Sênior) na execução de análises de dados de forma segura, eficiente e profissional.

## 🎯 Objetivo

Automatizar o processo completo de ETL (Extract, Transform, Load) e geração de relatórios analíticos em PDF, garantindo:

- ✅ Análise de dados sem sobrecarregar a memória
- ✅ Código Python robusto e executável na primeira tentativa
- ✅ Precisão matemática com Pandas
- ✅ Relatórios profissionais em PDF

## 🔄 Fluxo de Trabalho

### Etapa 1: Análise de Estrutura
- Lista arquivos CSV em `dados/brutos/`
- Lê apenas cabeçalhos (primeiras 10 linhas)
- Identifica schema (colunas e tipos de dados)
- Pergunta ao usuário qual análise realizar

### Etapa 2: Desenvolvimento do Script
- Cria `scripts/gerar_relatorio.py`
- Implementa funções de ETL
- Adiciona cálculo de KPIs com Pandas
- Implementa visualizações com Matplotlib
- Gera PDF com FPDF

### Etapa 3: Execução e Validação
- Executa: `python scripts/gerar_relatorio.py`
- Verifica geração do PDF
- Valida arquivos em `dados/processados/`
- Reporta sucesso e caminho do relatório

## 🚀 Como Usar

### Opção 1: Via Agente DataForge

1. Ative o agente DataForge:
   ```
   @_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
   ```

2. No menu do agente, escolha:
   ```
   [PW] Pipeline de ETL e Relatório Automatizado
   ```

3. Siga as instruções do workflow

### Opção 2: Referência Direta

```
@_bmad-output/bmb-creations/workflows/pipeline-etl-relatorio-automatizado/workflow.md
```

## 📁 Estrutura de Pastas Esperada

```
projeto/
├── dados/
│   ├── brutos/           # Arquivos CSV de entrada
│   └── processados/      # Relatórios e dados processados
├── scripts/              # Scripts Python
│   └── gerar_relatorio.py
└── _bmad-output/
    └── bmb-creations/
        └── workflows/
            └── pipeline-etl-relatorio-automatizado/
                ├── workflow.md
                └── README.md
```

## 🛠️ Stack Tecnológica

- **Python 3.x**
- **Pandas** - Processamento de dados
- **Matplotlib** - Visualizações
- **FPDF** - Geração de PDF

## ⚠️ Regras Críticas

1. **NUNCA** carregar datasets completos na memória do LLM
2. **SEMPRE** usar Pandas para cálculos (precisão matemática)
3. **SEMPRE** escrever código executável na primeira tentativa
4. **SEMPRE** respeitar a estrutura de pastas do projeto

## ✅ Checklist de Sucesso

Antes de considerar o workflow concluído:

- [ ] Todos os CSVs foram identificados
- [ ] Schema de cada arquivo foi analisado
- [ ] Script `scripts/gerar_relatorio.py` foi criado
- [ ] Código não possui erros de sintaxe
- [ ] Script foi executado via terminal
- [ ] PDF foi gerado em `dados/processados/`
- [ ] Usuário foi informado do caminho do relatório

## 📊 Exemplo de Saída

```
✅ Pipeline executado com sucesso!

📊 Arquivos gerados:
- Relatório PDF: dados/processados/relatorio_analitico.pdf
- Gráficos: dados/processados/grafico_vendas.png
- Dados processados: dados/processados/dados_limpos.csv

📈 KPIs calculados:
- Total de vendas: R$ 1.234.567,89
- Ticket médio: R$ 456,78
- Taxa de conversão: 23,45%

🎯 Próximos passos:
- Abrir o PDF para revisar o relatório completo
- Executar novamente com: python scripts/gerar_relatorio.py
```

## 🔗 Vinculação com Agente

Este workflow está vinculado ao agente **DataForge** através do item de menu:

```yaml
- trigger: PW or fuzzy match on pipeline-workflow
  exec: '{project-root}/_bmad-output/bmb-creations/workflows/pipeline-etl-relatorio-automatizado/workflow.md'
  description: '[PW] 🔄 Pipeline de ETL e Relatório Automatizado (Workflow Completo)'
```

## 📝 Notas de Implementação

### Para o Agente DataForge:
- Este workflow é seu guia operacional padrão
- Siga as etapas sequencialmente, sem pular passos
- Mantenha o foco em código executável, não em explicações teóricas

### Para o Usuário:
- Este workflow garante análise profissional
- Você receberá um relatório PDF completo ao final
- O processo é automatizado - apenas forneça os requisitos

## 🐛 Tratamento de Erros

| Erro | Causa | Solução |
|------|-------|---------|
| `FileNotFoundError` | CSV não encontrado | Verificar caminho em dados/brutos/ |
| `ModuleNotFoundError` | Biblioteca não instalada | `pip install pandas matplotlib fpdf` |
| `KeyError` | Coluna não existe | Verificar schema do CSV |
| PDF vazio | Erro na geração FPDF | Verificar lógica de add_page() |

## 📚 Recursos Adicionais

### Documentação do Workflow
- [Workflow Completo](workflow.md) - Especificação técnica completa
- [Diagrama de Fluxo](FLOW-DIAGRAM.md) - Visualização detalhada do processo
- [Exemplos Práticos](EXAMPLES.md) - Casos de uso reais e templates
- [Guia Rápido](../../QUICK-START-DATAFORGE.md) - Início rápido em 30 segundos

### Bibliotecas Python
- [Documentação Pandas](https://pandas.pydata.org/docs/)
- [Documentação Matplotlib](https://matplotlib.org/stable/contents.html)
- [Documentação FPDF](http://www.fpdf.org/)

## 📌 Versionamento

| Versão | Data | Mudanças |
|--------|------|----------|
| 1.0.0 | 2026-01-04 | Versão inicial do workflow |

---

**Criado por**: Wendy (Workflow Building Master) 🔄  
**Agente vinculado**: DataForge (Engenheiro de Dados Sênior) 🔧  
**Status**: ✅ Pronto para uso

