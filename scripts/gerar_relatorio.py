# scripts/gerar_relatorio.py
# Pipeline ETL Automatizado - Top Performers
# Gerado por: DataForge (Engenheiro de Dados Sênior)
# Análise: Produtos, Categorias e Vendedores Mais Vendidos

import pandas as pd
import matplotlib.pyplot as plt
from fpdf import FPDF
from datetime import datetime
import os

# ========== CONFIGURAÇÕES ==========
PASTA_BRUTOS = 'dados/brutos'
PASTA_PROCESSADOS = 'dados/processados'

# Criar pasta de saída se não existir
os.makedirs(PASTA_PROCESSADOS, exist_ok=True)

# ========== FUNÇÕES DE ETL ==========

def extrair_dados():
    """Extrai dados dos arquivos CSV em dados/brutos/"""
    print("   📥 Carregando datasets...")
    
    # Carregar datasets necessários
    orders = pd.read_csv(f'{PASTA_BRUTOS}/olist_orders_dataset.csv')
    order_items = pd.read_csv(f'{PASTA_BRUTOS}/olist_order_items_dataset.csv')
    products = pd.read_csv(f'{PASTA_BRUTOS}/olist_products_dataset.csv')
    sellers = pd.read_csv(f'{PASTA_BRUTOS}/olist_sellers_dataset.csv')
    translation = pd.read_csv(f'{PASTA_BRUTOS}/product_category_name_translation.csv')
    
    print(f"      ✓ Orders: {len(orders):,} registros")
    print(f"      ✓ Order Items: {len(order_items):,} registros")
    print(f"      ✓ Products: {len(products):,} registros")
    print(f"      ✓ Sellers: {len(sellers):,} registros")
    print(f"      ✓ Category Translation: {len(translation):,} registros")
    
    return {
        'orders': orders,
        'order_items': order_items,
        'products': products,
        'sellers': sellers,
        'translation': translation
    }

def transformar_dados(dados):
    """Limpa e transforma os dados"""
    print("   🔄 Transformando e integrando dados...")
    
    orders = dados['orders']
    order_items = dados['order_items']
    products = dados['products']
    sellers = dados['sellers']
    translation = dados['translation']
    
    # Filtrar apenas pedidos entregues
    orders_entregues = orders[orders['order_status'] == 'delivered'].copy()
    print(f"      ✓ Pedidos entregues: {len(orders_entregues):,}")
    
    # Juntar order_items com orders para pegar apenas itens entregues
    df = order_items.merge(
        orders_entregues[['order_id', 'order_purchase_timestamp']], 
        on='order_id', 
        how='inner'
    )
    
    # Adicionar informações de produtos
    df = df.merge(
        products[['product_id', 'product_category_name']], 
        on='product_id', 
        how='left'
    )
    
    # Adicionar tradução de categorias
    df = df.merge(
        translation, 
        on='product_category_name', 
        how='left'
    )
    
    # Adicionar informações de vendedores
    df = df.merge(
        sellers[['seller_id', 'seller_city', 'seller_state']], 
        on='seller_id', 
        how='left'
    )
    
    # Calcular receita total por item
    df['receita_total'] = df['price'] + df['freight_value']
    
    # Converter timestamp para datetime
    df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])
    
    print(f"      ✓ Dataset integrado: {len(df):,} itens")
    print(f"      ✓ Receita total: R$ {df['receita_total'].sum():,.2f}")
    
    return df

def calcular_kpis(df):
    """Calcula KPIs e métricas de Top Performers"""
    print("   📊 Calculando KPIs de Top Performers...")
    
    kpis = {}
    
    # KPIs Gerais
    kpis['total_itens_vendidos'] = len(df)
    kpis['receita_total'] = df['receita_total'].sum()
    kpis['ticket_medio'] = df['receita_total'].mean()
    kpis['total_produtos_unicos'] = df['product_id'].nunique()
    kpis['total_categorias'] = df['product_category_name_english'].nunique()
    kpis['total_vendedores'] = df['seller_id'].nunique()
    
    # Top 10 Produtos Mais Vendidos (por quantidade)
    top_produtos_qtd = df.groupby('product_id').size().sort_values(ascending=False).head(10)
    kpis['top_produtos_qtd'] = top_produtos_qtd
    
    # Top 10 Produtos Mais Vendidos (por receita)
    top_produtos_receita = df.groupby('product_id')['receita_total'].sum().sort_values(ascending=False).head(10)
    kpis['top_produtos_receita'] = top_produtos_receita
    
    # Top 10 Categorias Mais Vendidas (por quantidade)
    top_categorias_qtd = df.groupby('product_category_name_english').size().sort_values(ascending=False).head(10)
    kpis['top_categorias_qtd'] = top_categorias_qtd
    
    # Top 10 Categorias Mais Vendidas (por receita)
    top_categorias_receita = df.groupby('product_category_name_english')['receita_total'].sum().sort_values(ascending=False).head(10)
    kpis['top_categorias_receita'] = top_categorias_receita
    
    # Top 10 Vendedores Mais Vendidos (por quantidade)
    top_vendedores_qtd = df.groupby('seller_id').size().sort_values(ascending=False).head(10)
    kpis['top_vendedores_qtd'] = top_vendedores_qtd
    
    # Top 10 Vendedores Mais Vendidos (por receita)
    top_vendedores_receita = df.groupby('seller_id')['receita_total'].sum().sort_values(ascending=False).head(10)
    kpis['top_vendedores_receita'] = top_vendedores_receita
    
    # Top 5 Estados com Mais Vendedores Ativos
    top_estados_vendedores = df.groupby('seller_state')['seller_id'].nunique().sort_values(ascending=False).head(5)
    kpis['top_estados_vendedores'] = top_estados_vendedores
    
    print(f"      ✓ Total de itens vendidos: {kpis['total_itens_vendidos']:,}")
    print(f"      ✓ Receita total: R$ {kpis['receita_total']:,.2f}")
    print(f"      ✓ Ticket médio: R$ {kpis['ticket_medio']:,.2f}")
    print(f"      ✓ Produtos únicos: {kpis['total_produtos_unicos']:,}")
    print(f"      ✓ Categorias: {kpis['total_categorias']}")
    print(f"      ✓ Vendedores: {kpis['total_vendedores']:,}")
    
    return kpis

def gerar_visualizacoes(df, kpis):
    """Gera gráficos e salva em dados/processados/"""
    print("   📈 Gerando visualizações...")
    
    graficos = []
    
    # Configuração de estilo
    plt.style.use('seaborn-v0_8-darkgrid')
    
    # 1. Top 10 Categorias por Receita
    fig, ax = plt.subplots(figsize=(12, 6))
    top_cat = kpis['top_categorias_receita'].head(10)
    colors = plt.cm.viridis(range(len(top_cat)))
    top_cat.plot(kind='barh', ax=ax, color=colors)
    ax.set_xlabel('Receita Total (R$)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Categoria', fontsize=12, fontweight='bold')
    ax.set_title('Top 10 Categorias Mais Vendidas (Receita)', fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    
    # Formatar valores no eixo X
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x/1000:.0f}K'))
    
    plt.tight_layout()
    grafico1 = f'{PASTA_PROCESSADOS}/top_categorias_receita.png'
    plt.savefig(grafico1, dpi=300, bbox_inches='tight')
    plt.close()
    graficos.append(grafico1)
    print(f"      ✓ Gráfico salvo: {grafico1}")
    
    # 2. Top 10 Categorias por Quantidade
    fig, ax = plt.subplots(figsize=(12, 6))
    top_cat_qtd = kpis['top_categorias_qtd'].head(10)
    colors = plt.cm.plasma(range(len(top_cat_qtd)))
    top_cat_qtd.plot(kind='barh', ax=ax, color=colors)
    ax.set_xlabel('Quantidade de Itens Vendidos', fontsize=12, fontweight='bold')
    ax.set_ylabel('Categoria', fontsize=12, fontweight='bold')
    ax.set_title('Top 10 Categorias Mais Vendidas (Quantidade)', fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    
    plt.tight_layout()
    grafico2 = f'{PASTA_PROCESSADOS}/top_categorias_quantidade.png'
    plt.savefig(grafico2, dpi=300, bbox_inches='tight')
    plt.close()
    graficos.append(grafico2)
    print(f"      ✓ Gráfico salvo: {grafico2}")
    
    # 3. Top 10 Vendedores por Receita
    fig, ax = plt.subplots(figsize=(12, 6))
    top_vend = kpis['top_vendedores_receita'].head(10)
    # Encurtar IDs para visualização
    top_vend.index = [f"...{id[-8:]}" for id in top_vend.index]
    colors = plt.cm.coolwarm(range(len(top_vend)))
    top_vend.plot(kind='barh', ax=ax, color=colors)
    ax.set_xlabel('Receita Total (R$)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Vendedor ID', fontsize=12, fontweight='bold')
    ax.set_title('Top 10 Vendedores Mais Vendidos (Receita)', fontsize=14, fontweight='bold')
    ax.invert_yaxis()
    
    # Formatar valores no eixo X
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x/1000:.0f}K'))
    
    plt.tight_layout()
    grafico3 = f'{PASTA_PROCESSADOS}/top_vendedores_receita.png'
    plt.savefig(grafico3, dpi=300, bbox_inches='tight')
    plt.close()
    graficos.append(grafico3)
    print(f"      ✓ Gráfico salvo: {grafico3}")
    
    # 4. Top 5 Estados com Mais Vendedores
    fig, ax = plt.subplots(figsize=(10, 6))
    top_estados = kpis['top_estados_vendedores']
    colors = plt.cm.Set3(range(len(top_estados)))
    top_estados.plot(kind='bar', ax=ax, color=colors)
    ax.set_xlabel('Estado', fontsize=12, fontweight='bold')
    ax.set_ylabel('Número de Vendedores Únicos', fontsize=12, fontweight='bold')
    ax.set_title('Top 5 Estados com Mais Vendedores Ativos', fontsize=14, fontweight='bold')
    ax.set_xticklabels(ax.get_xticklabels(), rotation=0)
    
    plt.tight_layout()
    grafico4 = f'{PASTA_PROCESSADOS}/top_estados_vendedores.png'
    plt.savefig(grafico4, dpi=300, bbox_inches='tight')
    plt.close()
    graficos.append(grafico4)
    print(f"      ✓ Gráfico salvo: {grafico4}")
    
    return graficos

def gerar_pdf(kpis, graficos):
    """Gera relatório PDF final"""
    print("   📄 Gerando relatório PDF...")
    
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Página 1: Capa e KPIs Gerais
    pdf.add_page()
    
    # Cabeçalho
    pdf.set_font('Arial', 'B', 24)
    pdf.cell(0, 20, 'Relatório de Top Performers', ln=True, align='C')
    
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, f'Análise de Produtos, Categorias e Vendedores Mais Vendidos', ln=True, align='C')
    pdf.cell(0, 10, f'Gerado em: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}', ln=True, align='C')
    
    pdf.ln(10)
    
    # Linha separadora
    pdf.set_draw_color(0, 102, 204)
    pdf.set_line_width(0.5)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(10)
    
    # KPIs Gerais
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'KPIs Gerais', ln=True)
    pdf.ln(5)
    
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 8, f'Total de Itens Vendidos: {kpis["total_itens_vendidos"]:,}', ln=True)
    pdf.cell(0, 8, f'Receita Total: R$ {kpis["receita_total"]:,.2f}', ln=True)
    pdf.cell(0, 8, f'Ticket Médio: R$ {kpis["ticket_medio"]:.2f}', ln=True)
    pdf.cell(0, 8, f'Produtos Únicos: {kpis["total_produtos_unicos"]:,}', ln=True)
    pdf.cell(0, 8, f'Categorias Ativas: {kpis["total_categorias"]}', ln=True)
    pdf.cell(0, 8, f'Vendedores Ativos: {kpis["total_vendedores"]:,}', ln=True)
    
    pdf.ln(10)
    
    # Top 10 Categorias por Receita (Tabela)
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Top 10 Categorias por Receita', ln=True)
    pdf.ln(3)
    
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(10, 8, '#', border=1, align='C')
    pdf.cell(120, 8, 'Categoria', border=1, align='C')
    pdf.cell(60, 8, 'Receita (R$)', border=1, align='C')
    pdf.ln()
    
    pdf.set_font('Arial', '', 10)
    for idx, (categoria, receita) in enumerate(kpis['top_categorias_receita'].head(10).items(), 1):
        pdf.cell(10, 7, str(idx), border=1, align='C')
        # Limitar tamanho do nome da categoria
        cat_nome = str(categoria)[:40] if pd.notna(categoria) else 'N/A'
        pdf.cell(120, 7, cat_nome, border=1)
        pdf.cell(60, 7, f'R$ {receita:,.2f}', border=1, align='R')
        pdf.ln()
    
    # Página 2: Gráfico de Categorias por Receita
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Visualização: Top Categorias por Receita', ln=True)
    pdf.ln(5)
    
    if len(graficos) > 0 and os.path.exists(graficos[0]):
        pdf.image(graficos[0], x=10, y=pdf.get_y(), w=190)
    
    # Página 3: Gráfico de Categorias por Quantidade
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Visualização: Top Categorias por Quantidade', ln=True)
    pdf.ln(5)
    
    if len(graficos) > 1 and os.path.exists(graficos[1]):
        pdf.image(graficos[1], x=10, y=pdf.get_y(), w=190)
    
    # Página 4: Top 10 Vendedores (Tabela)
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Top 10 Vendedores por Receita', ln=True)
    pdf.ln(3)
    
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(10, 8, '#', border=1, align='C')
    pdf.cell(120, 8, 'Vendedor ID', border=1, align='C')
    pdf.cell(60, 8, 'Receita (R$)', border=1, align='C')
    pdf.ln()
    
    pdf.set_font('Arial', '', 9)
    for idx, (vendedor_id, receita) in enumerate(kpis['top_vendedores_receita'].head(10).items(), 1):
        pdf.cell(10, 7, str(idx), border=1, align='C')
        pdf.cell(120, 7, vendedor_id, border=1)
        pdf.cell(60, 7, f'R$ {receita:,.2f}', border=1, align='R')
        pdf.ln()
    
    pdf.ln(10)
    
    # Gráfico de Vendedores
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Visualização: Top Vendedores por Receita', ln=True)
    pdf.ln(5)
    
    if len(graficos) > 2 and os.path.exists(graficos[2]):
        pdf.image(graficos[2], x=10, y=pdf.get_y(), w=190)
    
    # Página 5: Estados e Insights
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Top 5 Estados com Mais Vendedores Ativos', ln=True)
    pdf.ln(3)
    
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(10, 8, '#', border=1, align='C')
    pdf.cell(120, 8, 'Estado', border=1, align='C')
    pdf.cell(60, 8, 'Vendedores', border=1, align='C')
    pdf.ln()
    
    pdf.set_font('Arial', '', 10)
    for idx, (estado, qtd_vendedores) in enumerate(kpis['top_estados_vendedores'].items(), 1):
        pdf.cell(10, 7, str(idx), border=1, align='C')
        pdf.cell(120, 7, estado, border=1)
        pdf.cell(60, 7, str(qtd_vendedores), border=1, align='C')
        pdf.ln()
    
    pdf.ln(10)
    
    if len(graficos) > 3 and os.path.exists(graficos[3]):
        pdf.image(graficos[3], x=10, y=pdf.get_y(), w=190)
    
    # Página 6: Insights
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Insights e Conclusões', ln=True)
    pdf.ln(5)
    
    pdf.set_font('Arial', '', 11)
    
    # Insight 1: Categoria líder
    top_categoria = kpis['top_categorias_receita'].index[0]
    top_categoria_receita = kpis['top_categorias_receita'].iloc[0]
    pdf.multi_cell(0, 7, f'1. A categoria "{top_categoria}" lidera em receita com R$ {top_categoria_receita:,.2f}, representando {(top_categoria_receita/kpis["receita_total"]*100):.1f}% da receita total.')
    pdf.ln(3)
    
    # Insight 2: Concentração de vendedores
    top_estado = kpis['top_estados_vendedores'].index[0]
    qtd_vendedores_estado = kpis['top_estados_vendedores'].iloc[0]
    pdf.multi_cell(0, 7, f'2. O estado de {top_estado} concentra {qtd_vendedores_estado} vendedores ativos, representando {(qtd_vendedores_estado/kpis["total_vendedores"]*100):.1f}% do total.')
    pdf.ln(3)
    
    # Insight 3: Top vendedor
    top_vendedor_receita = kpis['top_vendedores_receita'].iloc[0]
    pdf.multi_cell(0, 7, f'3. O vendedor mais performático gerou R$ {top_vendedor_receita:,.2f} em receita, representando {(top_vendedor_receita/kpis["receita_total"]*100):.1f}% do total.')
    pdf.ln(3)
    
    # Insight 4: Diversidade de produtos
    pdf.multi_cell(0, 7, f'4. A plataforma possui {kpis["total_produtos_unicos"]:,} produtos únicos distribuídos em {kpis["total_categorias"]} categorias, demonstrando alta diversidade de oferta.')
    
    # Rodapé
    pdf.ln(20)
    pdf.set_font('Arial', 'I', 9)
    pdf.set_text_color(128, 128, 128)
    pdf.cell(0, 10, 'Relatório gerado automaticamente por DataForge - Engenheiro de Dados Sênior', ln=True, align='C')
    pdf.cell(0, 5, 'Pipeline ETL: Python + Pandas + Matplotlib + FPDF', ln=True, align='C')
    
    # Salvar PDF
    caminho_pdf = f'{PASTA_PROCESSADOS}/relatorio_analitico.pdf'
    pdf.output(caminho_pdf)
    
    print(f"      ✓ PDF salvo: {caminho_pdf}")
    
    return caminho_pdf

# ========== PIPELINE PRINCIPAL ==========

def main():
    print("=" * 80)
    print("🚀 INICIANDO PIPELINE ETL - TOP PERFORMERS")
    print("=" * 80)
    print()
    
    # 1. Extração
    print("📥 ETAPA 1: Extração de Dados")
    dados = extrair_dados()
    print()
    
    # 2. Transformação
    print("🔄 ETAPA 2: Transformação e Integração")
    df_limpo = transformar_dados(dados)
    print()
    
    # 3. Análise
    print("📊 ETAPA 3: Cálculo de KPIs")
    kpis = calcular_kpis(df_limpo)
    print()
    
    # 4. Visualização
    print("📈 ETAPA 4: Geração de Visualizações")
    graficos = gerar_visualizacoes(df_limpo, kpis)
    print()
    
    # 5. Relatório
    print("📄 ETAPA 5: Geração de Relatório PDF")
    caminho_pdf = gerar_pdf(kpis, graficos)
    print()
    
    print("=" * 80)
    print("✅ PIPELINE CONCLUÍDO COM SUCESSO!")
    print("=" * 80)
    print()
    print(f"📊 Relatório salvo em: {caminho_pdf}")
    print(f"📈 Gráficos salvos em: {PASTA_PROCESSADOS}/")
    print()
    
    return caminho_pdf

if __name__ == "__main__":
    main()

