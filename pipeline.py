import pandas as pd
import os

# Definindo o caminho para a mesma pasta do script
base_path = os.path.dirname(os.path.abspath(__file__))
file_input = os.path.join(base_path, 'billing_cloud_raw.csv')
file_output = os.path.join(base_path, 'finops_gold_data.csv')

def process_finops_pipeline():
    # 1. CARGA (Equivalente à Bronze)
    if not os.path.exists(file_input):
        print(f"❌ Erro: O arquivo {file_input} não foi encontrado.")
        return

    df = pd.read_csv(file_input)

    # 2. TRATAMENTO E REGRAS DE NEGÓCIO (Equivalente à Silver)
    # Limpeza de nulos e conversão de data
    df = df.dropna(subset=['Cost_USD'])
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month_Year'] = df['Date'].dt.to_period('M').astype(str)

    # Regra de FinOps: Identificar desperdício (Low usage fora de produção)
    # 1 se for desperdício, 0 se estiver ok
    df['Is_Waste'] = ((df['Environment'] != 'Production') & (df['Usage_Percentage'] < 15)).astype(int)
    
    # Cálculo de economia potencial (80% do custo do recurso ocioso)
    df['Potential_Savings'] = df['Is_Waste'] * (df['Cost_USD'] * 0.8)

    # 3. AGREGAÇÃO PARA O DASHBOARD (Equivalente à Gold)
    df_gold = df.groupby(['Month_Year', 'Service', 'Environment']).agg({
        'Cost_USD': 'sum',
        'Usage_Percentage': 'mean',
        'Is_Waste': 'max',
        'Potential_Savings': 'sum'
    }).reset_index()

    # Renomeando colunas para o Power BI
    df_gold.columns = ['Mes_Ano', 'Servico', 'Ambiente', 'Custo_Total', 'Uso_Medio', 'Qtd_Recursos_Ociosos', 'Economia_Potencial']

    # SALVAMENTO
    df_gold.to_csv(file_output, index=False, sep=';', encoding='utf-16')
    print(f"✅ Sucesso! Tabela Gold gerada em: {file_output}")

if __name__ == "__main__":
    process_finops_pipeline()