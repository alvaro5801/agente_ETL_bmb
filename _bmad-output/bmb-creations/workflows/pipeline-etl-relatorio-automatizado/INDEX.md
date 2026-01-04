# 📚 Índice de Workflows BMAD

Este diretório contém workflows criados para automatizar processos complexos no projeto.

## 🔄 Workflows Disponíveis

### 1. Pipeline de ETL e Relatório Automatizado

**Caminho**: `pipeline-etl-relatorio-automatizado/workflow.md`

**Descrição**: Workflow completo para análise de dados, processamento ETL e geração de relatórios em PDF.

**Agente Vinculado**: DataForge (Engenheiro de Dados Sênior)

**Como Usar**:
```
@_bmad-output/bmb-creations/workflows/pipeline-etl-relatorio-automatizado/workflow.md
```

**Ou via agente**:
```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```
Depois escolha: `[PW] Pipeline de ETL e Relatório Automatizado`

**Etapas**:
1. Análise de Estrutura (reconhecimento dos dados)
2. Desenvolvimento do Script (codificação do pipeline)
3. Execução e Validação (execução e verificação)

**Stack**: Python + Pandas + Matplotlib + FPDF

**Status**: ✅ Pronto para uso

---

## 📖 Como Usar Workflows

### Método 1: Referência Direta
Mencione o caminho completo do workflow:
```
@_bmad-output/bmb-creations/workflows/[nome-do-workflow]/workflow.md
```

### Método 2: Via Agente
1. Ative o agente vinculado
2. Escolha o item do menu correspondente ao workflow
3. Siga as instruções

### Método 3: Execução Manual
1. Leia o arquivo `workflow.md`
2. Siga as etapas sequencialmente
3. Use os checklists de validação

---

## 🎯 Estrutura de um Workflow

Cada workflow contém:

- **Metadata**: ID, nome, versão, autor, agente vinculado
- **Descrição**: Objetivo e contexto
- **Fluxo de Execução**: Etapas detalhadas com instruções XML
- **Diagrama de Fluxo**: Visualização do processo
- **Regras Críticas**: Constraints e validações
- **Variáveis de Contexto**: Configurações e caminhos
- **Checklist de Sucesso**: Validação de qualidade
- **Tratamento de Erros**: Cenários comuns e soluções

---

## 📁 Estrutura de Diretórios

```
workflows/
├── INDEX.md                                    # Este arquivo
└── pipeline-etl-relatorio-automatizado/
    ├── workflow.md                             # Workflow principal
    └── README.md                               # Documentação
```

---

## 🔗 Workflows e Agentes

| Workflow | Agente | Trigger |
|----------|--------|---------|
| Pipeline de ETL e Relatório Automatizado | DataForge | `PW` |

---

## 📝 Convenções

### Nomenclatura de Workflows
- Use kebab-case: `nome-do-workflow`
- Seja descritivo: `pipeline-etl-relatorio-automatizado`
- Evite abreviações obscuras

### Estrutura de Pastas
```
workflow-name/
├── workflow.md      # Arquivo principal do workflow
├── README.md        # Documentação para usuários
└── examples/        # (Opcional) Exemplos de uso
```

### Versionamento
- Siga Semantic Versioning: MAJOR.MINOR.PATCH
- Documente mudanças no próprio arquivo workflow.md

---

## 🚀 Criando Novos Workflows

Para criar um novo workflow, use o Workflow Builder:

```
@_bmad/bmb/agents/workflow-builder.md
```

Depois escolha: `[CW] Create a new BMAD workflow`

---

## 📚 Recursos

- [BMAD Documentation](../..)
- [Workflow Builder Agent](_bmad/bmb/agents/workflow-builder.md)
- [Agent Builder](_bmad/bmb/agents/agent-builder.md)

---

**Última atualização**: 2026-01-04  
**Workflows disponíveis**: 1  
**Agentes com workflows**: 1

