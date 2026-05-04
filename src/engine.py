import pandas as pd
import streamlit as st

class DataProcessor:
    def __init__(self, file):
        self.df = self._load_data(file)
        
    def _load_data(self, file):
        try:
            df = pd.read_csv(file)
            # Padronização de colunas para evitar erros de case-sensitive
            df.columns = [c.strip().title() for c in df.columns]
            if 'Vendedor' in df.columns:
                df.rename(columns={'Vendedor': 'Representante'}, inplace=True)
            df['Data'] = pd.to_datetime(df['Data'])
            return df
        except Exception as e:
            st.error(f"Erro ao processar CSV: {e}")
            return None

    def apply_filters(self, representantes, categorias):
        filtered_df = self.df.copy()
        if representantes:
            filtered_df = filtered_df[filtered_df['Representante'].isin(representantes)]
        if categorias:
            filtered_df = filtered_df[filtered_df['Categoria'].isin(categorias)]
        return filtered_df

    def calculate_metrics(self, df, perc_comissao):
        df['Comissao'] = df['Valor'] * (perc_comissao / 100)
        metrics = {
            "total_vendas": df['Valor'].sum(),
            "total_comissao": df['Comissao'].sum(),
            "ticket_medio": df['Valor'].mean() if not df.empty else 0
        }
        return df, metrics