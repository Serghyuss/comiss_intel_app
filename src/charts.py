import plotly.express as px

def get_donut_chart(df):
    return px.pie(df, values='Valor', names='Representante', hole=0.5,
                 title="Market Share por Representante",
                 color_discrete_sequence=px.colors.qualitative.Prism)

def get_bar_chart(df):
    df_cat = df.groupby('Categoria', as_index=False)['Valor'].sum()
    return px.bar(df_cat, x='Categoria', y='Valor', color='Categoria',
                  title="Vendas por Categoria de Cliente")

def get_line_chart(df):
    df_daily = df.groupby(df['Data'].dt.date)[['Valor', 'Comissao']].sum().reset_index()
    return px.line(df_daily, x='Data', y=['Valor', 'Comissao'],
                  title="Evolução Temporal: Vendas vs Comissões",
                  markers=True)