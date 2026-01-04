# scripts/relatorio_temporal.py
# Relatório de Análises Temporais - Evolução e Sazonalidade de Vendas
# Gerado por: DataForge (Engenheiro de Dados Sênior)

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from fpdf import FPDF
from datetime import datetime
import os

# Configurações
PASTA_BRUTOS = 'dados/brutos'
PASTA_PROCESSADOS = 'dados/processados'
os.makedirs(PASTA_PROCESSADOS, exist_ok=True)

# Configurar matplotlib para melhor visualização
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

def carregar_dados():
    """Carrega e junta os datasets necessários"""
    print("📥 Carregando dados...")
    
    # Carregar datasets
    orders = pd.read_csv(f'{PASTA_BRUTOS}/olist_orders_dataset.csv')
    order_items = pd.read_csv(f'{PASTA_BRUTOS}/olist_order_items_dataset.csv')
    
    # Converter timestamps para datetime
    orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])
    
    # Filtrar apenas pedidos entregues
    orders_delivered = orders[orders['order_status'] == 'delivered'].copy()
    
    # Join com order_items para obter receita
    df = orders_delivered.merge(order_items, on='order_id', how='inner')
    
    # Calcular receita total (preço + frete)
    df['receita_total'] = df['price'] + df['freight_value']
    
    print(f"✅ Dados carregados: {len(df)} itens de pedido, {df['order_id'].nunique()} pedidos únicos")
    print(f"📅 Período: {df['order_purchase_timestamp'].min().date()} até {df['order_purchase_timestamp'].max().date()}")
    
    return df

def calcular_kpis_temporais(df):
    """Calcula KPIs temporais"""
    print("\n📊 Calculando KPIs temporais...")
    
    # Extrair componentes de data
    df['ano'] = df['order_purchase_timestamp'].dt.year
    df['mes'] = df['order_purchase_timestamp'].dt.month
    df['ano_mes'] = df['order_purchase_timestamp'].dt.to_period('M')
    df['trimestre'] = df['order_purchase_timestamp'].dt.to_period('Q')
    df['dia_semana'] = df['order_purchase_timestamp'].dt.day_name()
    
    # KPIs gerais
    kpis = {
        'receita_total': df['receita_total'].sum(),
        'num_pedidos': df['order_id'].nunique(),
        'num_produtos': len(df),
        'ticket_medio': df.groupby('order_id')['receita_total'].sum().mean(),
        'periodo_inicio': df['order_purchase_timestamp'].min(),
        'periodo_fim': df['order_purchase_timestamp'].max()
    }
    
    # Evolução mensal
    vendas_mensais = df.groupby('ano_mes').agg({
        'order_id': 'nunique',
        'receita_total': 'sum'
    }).reset_index()
    vendas_mensais.columns = ['ano_mes', 'num_pedidos', 'receita']
    vendas_mensais['ano_mes_dt'] = vendas_mensais['ano_mes'].dt.to_timestamp()
    
    # Evolução trimestral
    vendas_trimestrais = df.groupby('trimestre').agg({
        'order_id': 'nunique',
        'receita_total': 'sum'
    }).reset_index()
    vendas_trimestrais.columns = ['trimestre', 'num_pedidos', 'receita']
    
    # Sazonalidade por mês do ano (agregado)
    sazonalidade_mes = df.groupby('mes').agg({
        'order_id': 'nunique',
        'receita_total': 'sum'
    }).reset_index()
    sazonalidade_mes.columns = ['mes', 'num_pedidos', 'receita']
    
    # Dia da semana
    ordem_dias = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    vendas_dia_semana = df.groupby('dia_semana').agg({
        'order_id': 'nunique',
        'receita_total': 'sum'
    }).reindex(ordem_dias).reset_index()
    vendas_dia_semana.columns = ['dia_semana', 'num_pedidos', 'receita']
    
    print("✅ KPIs calculados!")
    
    return kpis, vendas_mensais, vendas_trimestrais, sazonalidade_mes, vendas_dia_semana

def gerar_graficos(vendas_mensais, vendas_trimestrais, sazonalidade_mes, vendas_dia_semana):
    """Gera gráficos de análise temporal"""
    print("\n📈 Gerando gráficos...")
    
    # 1. Evolução Mensal de Receita
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(vendas_mensais['ano_mes_dt'], vendas_mensais['receita'], 
            marker='o', linewidth=2, markersize=6, color='#2E86AB')
    ax.set_title('Evolução Mensal de Receita', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Mês', fontsize=12)
    ax.set_ylabel('Receita (R$)', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(f'{PASTA_PROCESSADOS}/evolucao_mensal_receita.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 2. Evolução Mensal de Pedidos
    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(vendas_mensais['ano_mes_dt'], vendas_mensais['num_pedidos'], 
            marker='s', linewidth=2, markersize=6, color='#A23B72')
    ax.set_title('Evolução Mensal de Pedidos', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Mês', fontsize=12)
    ax.set_ylabel('Número de Pedidos', fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(f'{PASTA_PROCESSADOS}/evolucao_mensal_pedidos.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 3. Receita por Trimestre
    fig, ax = plt.subplots(figsize=(12, 6))
    trimestres_str = [str(t) for t in vendas_trimestrais['trimestre']]
    bars = ax.bar(trimestres_str, vendas_trimestrais['receita'], color='#F18F01', alpha=0.8)
    ax.set_title('Receita por Trimestre', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Trimestre', fontsize=12)
    ax.set_ylabel('Receita (R$)', fontsize=12)
    ax.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=45, ha='right')
    
    # Adicionar valores nas barras
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'R$ {height:,.0f}',
                ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig(f'{PASTA_PROCESSADOS}/receita_trimestral.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 4. Sazonalidade - Receita por Mês do Ano
    fig, ax = plt.subplots(figsize=(12, 6))
    meses_nomes = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 
                   'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
    bars = ax.bar(meses_nomes, sazonalidade_mes['receita'], color='#06A77D', alpha=0.8)
    ax.set_title('Sazonalidade - Receita Agregada por Mês', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Mês do Ano', fontsize=12)
    ax.set_ylabel('Receita Total (R$)', fontsize=12)
    ax.grid(True, alpha=0.3, axis='y')
    
    # Destacar mês com maior receita
    max_idx = sazonalidade_mes['receita'].idxmax()
    bars[max_idx].set_color('#D62828')
    
    plt.tight_layout()
    plt.savefig(f'{PASTA_PROCESSADOS}/sazonalidade_mensal.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # 5. Vendas por Dia da Semana
    fig, ax = plt.subplots(figsize=(12, 6))
    dias_pt = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
    bars = ax.bar(dias_pt, vendas_dia_semana['num_pedidos'], color='#6A4C93', alpha=0.8)
    ax.set_title('Pedidos por Dia da Semana', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Dia da Semana', fontsize=12)
    ax.set_ylabel('Número de Pedidos', fontsize=12)
    ax.grid(True, alpha=0.3, axis='y')
    plt.xticks(rotation=45, ha='right')
    
    plt.tight_layout()
    plt.savefig(f'{PASTA_PROCESSADOS}/vendas_dia_semana.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ 5 gráficos gerados!")
    
    return [
        'evolucao_mensal_receita.png',
        'evolucao_mensal_pedidos.png',
        'receita_trimestral.png',
        'sazonalidade_mensal.png',
        'vendas_dia_semana.png'
    ]

def gerar_pdf(kpis, vendas_mensais, vendas_trimestrais, sazonalidade_mes, graficos):
    """Gera relatório PDF profissional"""
    print("\n📄 Gerando relatório PDF...")
    
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Página 1 - Capa e KPIs
    pdf.add_page()
    
    # Cabeçalho
    pdf.set_font('Arial', 'B', 24)
    pdf.set_text_color(46, 134, 171)
    pdf.cell(0, 15, 'Relatorio de Analises Temporais', 0, 1, 'C')
    
    pdf.set_font('Arial', '', 12)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 8, 'Evolucao de Vendas e Sazonalidade', 0, 1, 'C')
    
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(0, 6, f'Gerado em: {datetime.now().strftime("%d/%m/%Y às %H:%M")}', 0, 1, 'C')
    
    pdf.ln(10)
    
    # Linha divisória
    pdf.set_draw_color(46, 134, 171)
    pdf.set_line_width(0.5)
    pdf.line(20, pdf.get_y(), 190, pdf.get_y())
    pdf.ln(15)
    
    # Seção de KPIs Gerais
    pdf.set_font('Arial', 'B', 16)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, 'KPIs Gerais do Periodo', 0, 1, 'L')
    pdf.ln(5)
    
    # Box de KPIs
    pdf.set_fill_color(240, 248, 255)
    pdf.set_font('Arial', '', 11)
    
    kpi_data = [
        ('Periodo Analisado', f"{kpis['periodo_inicio'].strftime('%d/%m/%Y')} a {kpis['periodo_fim'].strftime('%d/%m/%Y')}"),
        ('Receita Total', f"R$ {kpis['receita_total']:,.2f}"),
        ('Numero de Pedidos', f"{kpis['num_pedidos']:,}"),
        ('Produtos Vendidos', f"{kpis['num_produtos']:,}"),
        ('Ticket Medio', f"R$ {kpis['ticket_medio']:,.2f}")
    ]
    
    for label, value in kpi_data:
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(70, 10, label + ':', 0, 0, 'L', True)
        pdf.set_font('Arial', '', 11)
        pdf.cell(0, 10, value, 0, 1, 'L', True)
    
    pdf.ln(10)
    
    # Insights de Tendência
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Insights de Tendencia', 0, 1, 'L')
    pdf.ln(3)
    
    # Calcular crescimento
    primeiro_mes = vendas_mensais.iloc[0]['receita']
    ultimo_mes = vendas_mensais.iloc[-1]['receita']
    crescimento = ((ultimo_mes - primeiro_mes) / primeiro_mes) * 100
    
    receita_media_mensal = vendas_mensais['receita'].mean()
    mes_maior_receita = vendas_mensais.loc[vendas_mensais['receita'].idxmax()]
    mes_menor_receita = vendas_mensais.loc[vendas_mensais['receita'].idxmin()]
    
    trimestre_melhor = vendas_trimestrais.loc[vendas_trimestrais['receita'].idxmax()]
    
    mes_sazonal_melhor = sazonalidade_mes.loc[sazonalidade_mes['receita'].idxmax()]
    meses_nomes = ['', 'Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
                   'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro']
    
    pdf.set_font('Arial', '', 10)
    pdf.set_text_color(50, 50, 50)
    
    insights = [
        f"- Crescimento do primeiro para o ultimo mes: {crescimento:+.1f}%",
        f"- Receita media mensal: R$ {receita_media_mensal:,.2f}",
        f"- Melhor mes: {mes_maior_receita['ano_mes']} com R$ {mes_maior_receita['receita']:,.2f}",
        f"- Pior mes: {mes_menor_receita['ano_mes']} com R$ {mes_menor_receita['receita']:,.2f}",
        f"- Melhor trimestre: {trimestre_melhor['trimestre']} com R$ {trimestre_melhor['receita']:,.2f}",
        f"- Sazonalidade: {meses_nomes[int(mes_sazonal_melhor['mes'])]} e o mes com maior receita agregada"
    ]
    
    for insight in insights:
        pdf.multi_cell(0, 6, insight)
    
    # Páginas de Gráficos
    for i, grafico in enumerate(graficos, 1):
        pdf.add_page()
        
        pdf.set_font('Arial', 'B', 14)
        pdf.set_text_color(46, 134, 171)
        
        titulos = [
            'Evolucao Mensal de Receita',
            'Evolucao Mensal de Pedidos',
            'Receita por Trimestre',
            'Sazonalidade - Receita por Mes',
            'Pedidos por Dia da Semana'
        ]
        
        pdf.cell(0, 10, f'{i}. {titulos[i-1]}', 0, 1, 'L')
        pdf.ln(5)
        
        # Adicionar gráfico
        img_path = f'{PASTA_PROCESSADOS}/{grafico}'
        if os.path.exists(img_path):
            pdf.image(img_path, x=10, w=190)
    
    # Página final - Rodapé
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, 'Conclusao', 0, 1, 'L')
    pdf.ln(5)
    
    pdf.set_font('Arial', '', 11)
    pdf.set_text_color(50, 50, 50)
    
    conclusao = f"""Este relatorio apresentou uma analise temporal completa das vendas, revelando padroes de evolucao e sazonalidade.

Os dados mostram que o negocio processou {kpis['num_pedidos']:,} pedidos no periodo analisado, gerando uma receita total de R$ {kpis['receita_total']:,.2f}.

A analise de tendencia mensal e trimestral permite identificar periodos de alta e baixa performance, enquanto a analise de sazonalidade revela padroes consistentes ao longo dos meses do ano.

Esses insights sao fundamentais para planejamento estrategico, gestao de estoque e campanhas de marketing direcionadas."""
    
    pdf.multi_cell(0, 6, conclusao)
    
    pdf.ln(15)
    pdf.set_font('Arial', 'I', 9)
    pdf.set_text_color(150, 150, 150)
    pdf.cell(0, 5, 'Relatorio gerado automaticamente por DataForge - Engenheiro de Dados Senior', 0, 1, 'C')
    pdf.cell(0, 5, 'Pipeline ETL: Python + Pandas + Matplotlib + FPDF', 0, 1, 'C')
    
    # Salvar PDF
    output_path = f'{PASTA_PROCESSADOS}/relatorio_temporal.pdf'
    pdf.output(output_path)
    
    print(f"✅ PDF gerado: {output_path}")
    
    return output_path

def main():
    """Pipeline principal"""
    print("=" * 80)
    print("🔄 PIPELINE ETL - RELATÓRIO DE ANÁLISES TEMPORAIS")
    print("=" * 80)
    print()
    
    # 1. Carregar dados
    df = carregar_dados()
    
    # 2. Calcular KPIs
    kpis, vendas_mensais, vendas_trimestrais, sazonalidade_mes, vendas_dia_semana = calcular_kpis_temporais(df)
    
    # 3. Gerar gráficos
    graficos = gerar_graficos(vendas_mensais, vendas_trimestrais, sazonalidade_mes, vendas_dia_semana)
    
    # 4. Gerar PDF
    pdf_path = gerar_pdf(kpis, vendas_mensais, vendas_trimestrais, sazonalidade_mes, graficos)
    
    print()
    print("=" * 80)
    print("✅ PIPELINE CONCLUÍDO COM SUCESSO!")
    print("=" * 80)
    print(f"\n📊 Relatório gerado: {pdf_path}")
    print(f"📈 Gráficos salvos em: {PASTA_PROCESSADOS}/")
    print()

if __name__ == "__main__":
    main()

