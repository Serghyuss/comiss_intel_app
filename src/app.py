import streamlit as st
from engine import DataProcessor
from charts import get_donut_chart, get_bar_chart, get_line_chart
from ai_analysis import AIAnalyst

st.set_page_config(page_title="Commission Intelligence", layout="wide")

# Sidebar
st.sidebar.title("⚙️ Configurações")
uploaded_file = st.sidebar.file_uploader("Upload do CSV de Vendas", type="csv")
perc = st.sidebar.slider("Percentual de Comissão (%)", 0.0, 20.0, 5.0)

if uploaded_file:
    # Inicia Processamento
    proc = DataProcessor(uploaded_file)
    
    # Filtros Dinâmicos
    rep_filter = st.sidebar.multiselect("Filtrar Representante", proc.df['Representante'].unique())
    cat_filter = st.sidebar.multiselect("Filtrar Categoria", proc.df['Categoria'].unique())
    
    df_filtered = proc.apply_filters(rep_filter, cat_filter)
    df_final, metrics = proc.calculate_metrics(df_filtered, perc)

    # Topo: KPIs
    c1, c2, c3 = st.columns(3)
    c1.metric("Vendas Totais", f"R$ {metrics['total_vendas']:,.2f}")
    c2.metric("Comissões a Pagar", f"R$ {metrics['total_comissao']:,.2f}")
    c3.metric("Ticket Médio", f"R$ {metrics['ticket_medio']:,.2f}")

    # Dashboard
    row1_c1, row1_c2 = st.columns(2)
    with row1_c1:
        st.plotly_chart(get_donut_chart(df_final), use_container_width=True)
    with row1_c2:
        st.plotly_chart(get_bar_chart(df_final), use_container_width=True)

    st.plotly_chart(get_line_chart(df_final), use_container_width=True)

    # PLUS: AI Insight
    if st.button("🤖 Gerar Insight da IA"):
        with st.spinner("Claude analisando dados..."):
            analyst = AIAnalyst()
            top_v = df_final.groupby('Representante')['Valor'].sum().idxmax()
            insight = analyst.analyze_performance(metrics, top_v)
            st.info(f"**Análise Executiva:** {insight}")
else:
    st.title("📊 Commission Intelligence")
    st.write("Por favor, suba um arquivo CSV para começar a análise.")