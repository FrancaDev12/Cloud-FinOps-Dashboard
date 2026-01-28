import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_finops_data(rows=1000):
    services = ['Databricks', 'AWS EC2', 'Azure SQL', 'S3 Storage', 'Lambda Functions', 'Google BigQuery']
    # Forçamos uma distribuição igualitária entre os ambientes
    environments = ['Production', 'Development', 'Staging']
    
    data = []
    start_date = datetime(2025, 1, 1)

    for i in range(rows):
        date = start_date + timedelta(days=random.randint(0, 360))
        service = random.choice(services)
        env = random.choice(environments) # Aqui ele vai pegar Dev e Staging agora
        
        # Se for Dev ou Staging, forçamos um uso baixo para gerar "Waste"
        if env != 'Production':
            usage = random.uniform(1, 14) # Sempre abaixo de 15%
        else:
            usage = random.uniform(40, 95)
        
        base_cost = {'Databricks': 80, 'AWS EC2': 50, 'Azure SQL': 60, 'S3 Storage': 15, 'Lambda Functions': 10, 'Google BigQuery': 70}
        cost = base_cost[service] * (usage / 5) * random.uniform(0.9, 1.1)

        data.append([date, service, env, round(usage, 2), round(cost, 2), f"RES-{random.randint(1000, 9999)}"])

    df = pd.DataFrame(data, columns=['Date', 'Service', 'Environment', 'Usage_Percentage', 'Cost_USD', 'Resource_ID'])
    df.to_csv('billing_cloud_raw.csv', index=False)
    print("✅ Novo arquivo 'billing_cloud_raw.csv' gerado com dados de desperdício!")

generate_finops_data()