# scripts/analisar_schema.py
# Análise de Schema dos Dados
# Gerado por: DataForge (Engenheiro de Dados Sênior)

import pandas as pd
import os

PASTA_BRUTOS = 'dados/brutos'

def analisar_schema():
    """Analisa schema dos CSVs sem carregar datasets completos"""
    arquivos = [f for f in os.listdir(PASTA_BRUTOS) if f.endswith('.csv')]
    
    print("=" * 80)
    print("📊 ANÁLISE DE SCHEMA - DADOS OLIST E-COMMERCE")
    print("=" * 80)
    print()
    
    for arquivo in sorted(arquivos):
        caminho = os.path.join(PASTA_BRUTOS, arquivo)
        
        # Ler apenas as primeiras 5 linhas
        df_sample = pd.read_csv(caminho, nrows=5)
        
        print(f"📁 Arquivo: {arquivo}")
        print(f"   Colunas: {len(df_sample.columns)}")
        print(f"   Schema:")
        
        for col, dtype in df_sample.dtypes.items():
            print(f"      - {col}: {dtype}")
        
        print()
    
    print("=" * 80)
    print("✅ Análise de schema concluída!")
    print("=" * 80)

if __name__ == "__main__":
    analisar_schema()

