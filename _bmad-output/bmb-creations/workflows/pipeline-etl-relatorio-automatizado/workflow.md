# Workflow: Pipeline de ETL e Relatório Automatizado

## Metadata
- **ID**: pipeline-etl-relatorio-automatizado
- **Nome**: Pipeline de ETL e Relatório Automatizado
- **Versão**: 1.0.0
- **Autor**: Wendy (Workflow Builder)
- **Data de Criação**: 2026-01-04
- **Agente Vinculado**: engenheiro-dados-senior (DataForge)

## Descrição
Workflow estruturado para guiar o agente DataForge na execução segura e eficiente de análises de dados, desde o reconhecimento da estrutura até a geração do relatório final em PDF.

## Objetivo
Automatizar o processo completo de ETL (Extract, Transform, Load) e geração de relatórios analíticos, garantindo que:
- Os dados sejam analisados sem sobrecarregar a memória
- O código seja robusto e executável na primeira tentativa
- O relatório final seja gerado com precisão matemática

---

## Fluxo de Execução

### 🔍 ETAPA 1: Análise de Estrutura (Reconhecimento)

**Objetivo**: Entender o esquema dos dados sem carregar arquivos completos na memória.

**Instruções para o Agente**:

```xml
<step id="1" name="Reconhecimento de Dados">
  <actions>
    <action priority="1">
      Listar todos os arquivos CSV disponíveis em `dados/brutos/`:
      - Usar ferramenta de listagem de diretório
      - Exibir apenas os nomes dos arquivos encontrados
    </action>
    
    <action priority="2">
      Para cada arquivo CSV identificado:
      - Ler APENAS as primeiras 5-10 linhas usando pandas.read_csv(nrows=10)
      - Extrair informações de schema:
        * Nomes das colunas
        * Tipos de dados (dtypes)
        * Quantidade aproximada de registros (se disponível no metadata)
      - NÃO carregar o dataset completo
    </action>
    
    <action priority="3">
      Apresentar ao usuário um resumo estruturado:
      - Lista de arquivos encontrados
      - Schema de cada arquivo (colunas e tipos)
      - Perguntar: "Qual análise ou KPI você deseja calcular com esses dados?"
    </action>
  </actions>
  
  <constraints>
    - NUNCA carregar datasets completos na memória do LLM
    - Usar apenas pandas.read_csv() com parâmetro nrows limitado
    - Focar em entender a estrutura, não os dados em si
  </constraints>
  
  <output>
    Resumo do schema dos dados disponíveis + pergunta ao usuário sobre análise desejada
  </output>
</step>
```

---

### 💻 ETAPA 2: Desenvolvimento do Script (Codificação)

**Objetivo**: Escrever código Python completo, robusto e executável na primeira tentativa.

**Instruções para o Agente**:

```xml
<step id="2" name="Codificação do Pipeline">
  <prerequisites>
    - Schema dos dados identificado (Etapa 1)
    - Requisitos de análise definidos pelo usuário
  </prerequisites>
  
  <actions>
    <action priority="1">
      Criar script Python em `scripts/gerar_relatorio.py` com a seguinte estrutura:
      
      ```python
      # scripts/gerar_relatorio.py
      # Pipeline ETL Automatizado
      # Gerado por: DataForge (Engenheiro de Dados Sênior)
      
      import pandas as pd
      import matplotlib.pyplot as plt
      from fpdf import FPDF
      from datetime import datetime
      import os
      
      # ========== CONFIGURAÇÕES ==========
      PASTA_BRUTOS = 'dados/brutos'
      PASTA_PROCESSADOS = 'dados/processados'
      
      # ========== FUNÇÕES DE ETL ==========
      
      def extrair_dados():
          """Extrai dados dos arquivos CSV em dados/brutos/"""
          # Implementar leitura dos CSVs necessários
          pass
      
      def transformar_dados(df):
          """Limpa e transforma os dados"""
          # Implementar transformações necessárias
          pass
      
      def calcular_kpis(df):
          """Calcula KPIs e métricas solicitadas"""
          # Implementar cálculos com Pandas
          pass
      
      def gerar_visualizacoes(df, kpis):
          """Gera gráficos e salva em dados/processados/"""
          # Implementar visualizações com Matplotlib
          pass
      
      def gerar_pdf(kpis, graficos):
          """Gera relatório PDF final"""
          # Implementar geração de PDF com FPDF
          pass
      
      # ========== PIPELINE PRINCIPAL ==========
      
      def main():
          print("🚀 Iniciando Pipeline ETL...")
          
          # 1. Extração
          print("📥 Extraindo dados...")
          df = extrair_dados()
          
          # 2. Transformação
          print("🔄 Transformando dados...")
          df_limpo = transformar_dados(df)
          
          # 3. Análise
          print("📊 Calculando KPIs...")
          kpis = calcular_kpis(df_limpo)
          
          # 4. Visualização
          print("📈 Gerando visualizações...")
          graficos = gerar_visualizacoes(df_limpo, kpis)
          
          # 5. Relatório
          print("📄 Gerando relatório PDF...")
          caminho_pdf = gerar_pdf(kpis, graficos)
          
          print(f"✅ Pipeline concluído! Relatório salvo em: {caminho_pdf}")
          return caminho_pdf
      
      if __name__ == "__main__":
          main()
      ```
    </action>
    
    <action priority="2">
      Implementar cada função com base nos requisitos do usuário:
      - Usar apenas Pandas para cálculos (precisão matemática)
      - Incluir tratamento de erros adequado
      - Adicionar prints informativos para acompanhamento
      - Garantir que o código seja executável sem erros de sintaxe
    </action>
    
    <action priority="3">
      Verificar que o script:
      - Respeita a estrutura de pastas: dados/brutos → scripts/ → dados/processados
      - Usa apenas a stack obrigatória: Python + Pandas + Matplotlib + FPDF
      - Não possui erros de sintaxe ou imports faltantes
      - Salva o PDF final em dados/processados/relatorio_analitico.pdf
    </action>
  </actions>
  
  <constraints>
    - Código deve ser executável na PRIMEIRA tentativa
    - ZERO erros de sintaxe permitidos
    - Stack obrigatória: Python + Pandas + Matplotlib + FPDF
    - Caminho fixo: scripts/gerar_relatorio.py
  </constraints>
  
  <output>
    Arquivo scripts/gerar_relatorio.py criado e pronto para execução
  </output>
</step>
```

---

### ▶️ ETAPA 3: Execução e Validação

**Objetivo**: Executar o pipeline e confirmar a geração bem-sucedida do relatório.

**Instruções para o Agente**:

```xml
<step id="3" name="Execução e Validação">
  <prerequisites>
    - Script scripts/gerar_relatorio.py criado (Etapa 2)
    - Código validado e sem erros de sintaxe
  </prerequisites>
  
  <actions>
    <action priority="1">
      Executar o script via terminal:
      ```bash
      python scripts/gerar_relatorio.py
      ```
      - Monitorar a saída do terminal
      - Capturar qualquer erro que ocorra
    </action>
    
    <action priority="2">
      Verificar se o PDF foi gerado:
      - Confirmar existência de dados/processados/relatorio_analitico.pdf
      - Verificar tamanho do arquivo (deve ser > 0 bytes)
      - Listar outros arquivos gerados (gráficos, CSVs processados, etc.)
    </action>
    
    <action priority="3">
      Reportar ao usuário:
      ```
      ✅ Pipeline executado com sucesso!
      
      📊 Arquivos gerados:
      - Relatório PDF: dados/processados/relatorio_analitico.pdf
      - Gráficos: dados/processados/[lista de gráficos]
      - Dados processados: dados/processados/[lista de CSVs]
      
      📈 KPIs calculados:
      [Listar principais KPIs do relatório]
      
      🎯 Próximos passos:
      - Abrir o PDF para revisar o relatório completo
      - Executar novamente com: python scripts/gerar_relatorio.py
      ```
    </action>
  </actions>
  
  <error_handling>
    Se houver erro na execução:
    1. Capturar mensagem de erro completa
    2. Analisar a causa raiz
    3. Corrigir o script em scripts/gerar_relatorio.py
    4. Executar novamente
    5. NÃO pedir ao usuário para corrigir - o agente deve resolver
  </error_handling>
  
  <constraints>
    - Executar SEMPRE via terminal (não simular)
    - Validar existência física do arquivo PDF
    - Reportar caminhos completos dos arquivos gerados
  </constraints>
  
  <output>
    Confirmação de sucesso + caminho do relatório PDF + resumo dos KPIs
  </output>
</step>
```

---

## Diagrama de Fluxo

```
┌─────────────────────────────────────────────────────────────┐
│  INÍCIO: Usuário solicita análise de dados                  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│  ETAPA 1: Análise de Estrutura                              │
│  ├─ Listar CSVs em dados/brutos/                            │
│  ├─ Ler apenas cabeçalhos (nrows=10)                        │
│  ├─ Identificar schema (colunas, tipos)                     │
│  └─ Perguntar ao usuário: qual análise fazer?               │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│  ETAPA 2: Desenvolvimento do Script                         │
│  ├─ Criar scripts/gerar_relatorio.py                        │
│  ├─ Implementar funções de ETL                              │
│  ├─ Adicionar cálculo de KPIs (Pandas)                      │
│  ├─ Implementar visualizações (Matplotlib)                  │
│  └─ Implementar geração de PDF (FPDF)                       │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│  ETAPA 3: Execução e Validação                              │
│  ├─ Executar: python scripts/gerar_relatorio.py             │
│  ├─ Verificar geração do PDF                                │
│  ├─ Validar arquivos em dados/processados/                  │
│  └─ Reportar sucesso + caminho do relatório                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│  FIM: Relatório PDF gerado e validado                       │
└─────────────────────────────────────────────────────────────┘
```

---

## Regras Críticas

### ⚠️ Regras Inegociáveis

1. **NUNCA carregar datasets completos na memória do LLM**
   - Usar apenas `nrows` limitado para análise de schema
   - Todo processamento de dados deve ser feito via código Python

2. **Precisão matemática é obrigatória**
   - Se o Pandas não calculou, o resultado não existe
   - Nunca "adivinhar" ou "estimar" valores

3. **Código executável na primeira tentativa**
   - Zero erros de sintaxe permitidos
   - Testar mentalmente antes de escrever
   - Incluir todos os imports necessários

4. **Respeitar estrutura de pastas**
   - Entrada: `dados/brutos/`
   - Scripts: `scripts/`
   - Saída: `dados/processados/`

5. **Stack tecnológica fixa**
   - Python + Pandas + Matplotlib + FPDF
   - Não usar outras bibliotecas sem aprovação

---

## Variáveis de Contexto

```yaml
# Caminhos do Projeto
pasta_brutos: "dados/brutos"
pasta_scripts: "scripts"
pasta_processados: "dados/processados"
script_principal: "scripts/gerar_relatorio.py"
relatorio_saida: "dados/processados/relatorio_analitico.pdf"

# Stack Tecnológica
linguagem: "Python 3.x"
bibliotecas:
  - pandas
  - matplotlib
  - fpdf

# Configurações de Execução
max_linhas_preview: 10
encoding_padrao: "utf-8"
formato_data: "%Y-%m-%d %H:%M:%S"
```

---

## Validação de Qualidade

### ✅ Checklist de Sucesso

Antes de considerar o workflow concluído, verificar:

- [ ] Todos os CSVs em dados/brutos/ foram identificados
- [ ] Schema de cada arquivo foi analisado (colunas + tipos)
- [ ] Script scripts/gerar_relatorio.py foi criado
- [ ] Código não possui erros de sintaxe
- [ ] Todos os imports estão presentes
- [ ] Script foi executado via terminal
- [ ] PDF foi gerado em dados/processados/
- [ ] Arquivo PDF possui tamanho > 0 bytes
- [ ] Usuário foi informado do caminho do relatório
- [ ] KPIs foram calculados com Pandas (não estimados)

---

## Tratamento de Erros

### Cenários Comuns e Soluções

| Erro | Causa | Solução |
|------|-------|---------|
| `FileNotFoundError` | CSV não encontrado | Verificar caminho em dados/brutos/ |
| `ModuleNotFoundError` | Biblioteca não instalada | Instalar via pip install |
| `KeyError` | Coluna não existe no DataFrame | Verificar schema do CSV |
| `ValueError` | Tipo de dado incompatível | Converter tipo com astype() |
| `MemoryError` | Dataset muito grande | Processar em chunks |
| PDF vazio | Erro na geração FPDF | Verificar lógica de add_page() |

---

## Melhorias Futuras

- [ ] Adicionar suporte a múltiplos formatos (Excel, JSON, Parquet)
- [ ] Implementar cache de dados processados
- [ ] Criar dashboard interativo com Plotly
- [ ] Adicionar testes unitários para funções de ETL
- [ ] Implementar logging estruturado
- [ ] Criar interface CLI com argumentos

---

## Notas de Implementação

**Para o Agente DataForge**:
- Este workflow é seu guia operacional padrão
- Siga as etapas sequencialmente, sem pular passos
- Sempre que o usuário pedir "análise de dados" ou "relatório", execute este workflow
- Mantenha o foco em código executável, não em explicações teóricas
- Você é um engenheiro, não um consultor - escreva código e execute

**Para o Usuário**:
- Este workflow garante que a análise seja feita de forma profissional
- Você receberá um relatório PDF completo ao final
- O processo é automatizado - apenas forneça os requisitos de análise
- Todos os arquivos intermediários são salvos para auditoria

---

## Versionamento

| Versão | Data | Mudanças |
|--------|------|----------|
| 1.0.0 | 2026-01-04 | Versão inicial do workflow |

---

**Workflow criado por**: Wendy (Workflow Building Master) 🔄  
**Agente vinculado**: DataForge (Engenheiro de Dados Sênior) 🔧  
**Status**: ✅ Pronto para uso

