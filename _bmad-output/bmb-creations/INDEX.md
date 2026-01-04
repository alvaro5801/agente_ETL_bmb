# 📑 Índice Rápido - BMB Creations

## 🎯 Acesso Rápido

### 🤖 Ativar Agente DataForge
```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```

### 🔄 Executar Workflow Completo
1. Ative o agente (comando acima)
2. Digite: `PW`

### 📚 Documentação Principal
- [README Principal](README.md)
- [Guia Rápido (30s)](QUICK-START-DATAFORGE.md)
- [Sumário de Criação](WORKFLOW-CREATION-SUMMARY.md)

---

## 📂 Mapa de Arquivos

### Agente DataForge
| Arquivo | Descrição | Uso |
|---------|-----------|-----|
| [engenheiro-dados-senior.agent.md](engenheiro-dados-senior.agent.md) | Agente (formato BMAD) | Ativar agente |
| [engenheiro-dados-senior.agent.yaml](engenheiro-dados-senior.agent.yaml) | Agente (formato YAML) | Referência |
| [agent-plan-engenheiro-dados-senior.md](agent-plan-engenheiro-dados-senior.md) | Plano original | Referência |

### Workflow Pipeline ETL
| Arquivo | Descrição | Uso |
|---------|-----------|-----|
| [workflow.md](workflows/pipeline-etl-relatorio-automatizado/workflow.md) | Especificação técnica | Referência direta |
| [README.md](workflows/pipeline-etl-relatorio-automatizado/README.md) | Documentação | Entender o workflow |
| [FLOW-DIAGRAM.md](workflows/pipeline-etl-relatorio-automatizado/FLOW-DIAGRAM.md) | Diagramas visuais | Visualizar processo |
| [EXAMPLES.md](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md) | Exemplos práticos | Aprender com casos reais |

### Guias e Índices
| Arquivo | Descrição | Uso |
|---------|-----------|-----|
| [QUICK-START-DATAFORGE.md](QUICK-START-DATAFORGE.md) | Guia rápido | Começar em 30s |
| [WORKFLOW-CREATION-SUMMARY.md](WORKFLOW-CREATION-SUMMARY.md) | Sumário de criação | Entender implementação |
| [workflows/INDEX.md](workflows/INDEX.md) | Índice de workflows | Listar workflows |
| [README.md](README.md) | README principal | Visão geral completa |
| [INDEX.md](INDEX.md) | Este arquivo | Navegação rápida |

---

## 🎯 Fluxo de Uso Recomendado

```
1. Primeira Vez
   └─> Leia: QUICK-START-DATAFORGE.md
       └─> Ative: engenheiro-dados-senior.agent.md
           └─> Execute: PW
               └─> Sucesso! ✅

2. Uso Regular
   └─> Ative: engenheiro-dados-senior.agent.md
       └─> Execute: PW ou EP
           └─> Sucesso! ✅

3. Dúvidas
   └─> Leia: EXAMPLES.md
       └─> Ou: CH (chat com agente)

4. Problemas
   └─> Leia: QUICK-START-DATAFORGE.md (seção "Solução de Problemas")
       └─> Ou: CH (chat com agente)

5. Customização
   └─> Edite: scripts/gerar_relatorio.py
       └─> Execute: python scripts/gerar_relatorio.py
           └─> Sucesso! ✅
```

---

## 🔍 Busca Rápida

### Quero...

**...começar agora (30s)**
→ [QUICK-START-DATAFORGE.md](QUICK-START-DATAFORGE.md)

**...ver exemplos práticos**
→ [EXAMPLES.md](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md)

**...entender o processo**
→ [FLOW-DIAGRAM.md](workflows/pipeline-etl-relatorio-automatizado/FLOW-DIAGRAM.md)

**...ler a documentação completa**
→ [README.md](README.md)

**...ver detalhes técnicos**
→ [workflow.md](workflows/pipeline-etl-relatorio-automatizado/workflow.md)

**...entender como foi criado**
→ [WORKFLOW-CREATION-SUMMARY.md](WORKFLOW-CREATION-SUMMARY.md)

**...ativar o agente**
→ `@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md`

**...executar o workflow**
→ Ative o agente, depois: `PW`

**...resolver um problema**
→ [QUICK-START-DATAFORGE.md](QUICK-START-DATAFORGE.md) (seção "Solução de Problemas")

**...customizar o script**
→ Edite: `scripts/gerar_relatorio.py`

**...criar novo workflow**
→ `@_bmad/bmb/agents/workflow-builder.md`

---

## 📊 Estatísticas

- **Agentes criados**: 1 (DataForge)
- **Workflows disponíveis**: 1 (Pipeline ETL)
- **Arquivos de documentação**: 9
- **Exemplos práticos**: 8
- **Linhas de documentação**: ~3.000+
- **Status**: ✅ Pronto para uso

---

## 🎓 Recursos de Aprendizado

### Nível Iniciante
1. [QUICK-START-DATAFORGE.md](QUICK-START-DATAFORGE.md) - Comece aqui
2. [README.md](README.md) - Visão geral
3. [EXAMPLES.md](workflows/pipeline-etl-relatorio-automatizado/EXAMPLES.md) - Aprenda com exemplos

### Nível Intermediário
1. [FLOW-DIAGRAM.md](workflows/pipeline-etl-relatorio-automatizado/FLOW-DIAGRAM.md) - Entenda o fluxo
2. [workflow.md](workflows/pipeline-etl-relatorio-automatizado/workflow.md) - Especificação técnica
3. Scripts gerados em `scripts/` - Analise o código

### Nível Avançado
1. [WORKFLOW-CREATION-SUMMARY.md](WORKFLOW-CREATION-SUMMARY.md) - Implementação
2. [engenheiro-dados-senior.agent.yaml](engenheiro-dados-senior.agent.yaml) - Estrutura do agente
3. Customize workflows e crie novos agentes

---

## 🔗 Links Externos

### Bibliotecas Python
- [Pandas](https://pandas.pydata.org/docs/)
- [Matplotlib](https://matplotlib.org/stable/contents.html)
- [FPDF](http://www.fpdf.org/)

### BMAD System
- Workflow Builder: `@_bmad/bmb/agents/workflow-builder.md`
- Agent Builder: `@_bmad/bmb/agents/agent-builder.md`
- Module Builder: `@_bmad/bmb/agents/module-builder.md`

---

## 📞 Comandos Úteis

### Terminal
```bash
# Criar estrutura de pastas
mkdir -p dados/brutos dados/processados scripts

# Instalar dependências
pip install pandas matplotlib fpdf

# Executar pipeline
python scripts/gerar_relatorio.py

# Listar arquivos gerados
ls -lh dados/processados/
```

### No Chat
```
# Ativar agente
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md

# Comandos do menu
PW  - Pipeline completo (recomendado)
AE  - Analisar estrutura
CP  - Criar pipeline
GR  - Gerar relatório
AC  - Análise customizada
EP  - Executar pipeline
CH  - Chat livre
MH  - Mostrar menu
DA  - Sair
```

---

## 🎯 Checklist de Uso

### Antes de Começar
- [ ] Estrutura de pastas criada (`dados/brutos/`, `dados/processados/`, `scripts/`)
- [ ] Dependências instaladas (`pandas`, `matplotlib`, `fpdf`)
- [ ] CSVs colocados em `dados/brutos/`
- [ ] Lido o guia rápido

### Durante o Uso
- [ ] Agente ativado
- [ ] Workflow executado (PW)
- [ ] Análise descrita claramente
- [ ] Script criado sem erros
- [ ] Pipeline executado com sucesso

### Após a Execução
- [ ] PDF gerado em `dados/processados/`
- [ ] Gráficos salvos
- [ ] KPIs verificados
- [ ] Relatório revisado

---

## 🌟 Próximo Passo

**Comece agora!**

```
@_bmad-output/bmb-creations/engenheiro-dados-senior.agent.md
```

Digite: `PW`

---

**Criado por**: Wendy (Workflow Building Master) 🔄  
**Data**: 2026-01-04  
**Versão**: 1.0.0

