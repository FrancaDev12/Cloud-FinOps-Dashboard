# Cloud FinOps Dashboard & Data Pipeline ☁️💰

Este projeto apresenta uma solução completa de **Engenharia de Dados e Business Intelligence** focada em FinOps (Financial Operations). O objetivo é monitorar custos de infraestrutura em nuvem (AWS, Azure, GCP) e identificar oportunidades de economia através da análise de subutilização de recursos.

## 1. O Problema de Negócio
Empresas que utilizam arquiteturas em nuvem frequentemente enfrentam desperdícios financeiros devido a recursos ociosos, especialmente em ambientes de Desenvolvimento e Homologação. Este projeto automatiza a identificação desses gastos para apoiar a tomada de decisão executiva.

## 2. Tecnologias Utilizadas
* **Python:** Geração de massa de dados sintéticos e simulação de ambiente de produção.
* **Pandas (Data Wrangling):** Processamento e limpeza dos dados, seguindo a lógica de camadas (Bronze/Silver/Gold).
* **Power BI:** Visualização de dados avançada com medidas DAX e design focado em UX (User Experience).
* **Agnóstico a Plataformas:** Desenvolvido localmente via VS Code, mas estruturado com lógica compatível para implantação em **Databricks/PySpark**.

## 3. Arquitetura de Dados (Medallion Architecture)
O pipeline foi estruturado em três etapas principais:
1.  **Bronze (Raw):** Ingestão dos dados brutos de faturamento em CSV.
2.  **Silver (Processed):** Limpeza de nulos, tipagem de datas e aplicação da **Regra de Negócio FinOps** (Classificação de desperdício em recursos com uso < 15% fora de produção).
3.  **Gold (Aggregated):** Tabelas agregadas por mês, serviço e ambiente para otimização de performance no dashboard.

## 4. KPIs Principais
* **Total Cost:** Visão geral do gasto bruto.
* **Potential Savings:** Valor identificado que pode ser economizado imediatamente.
* **Efficiency Score:** Indicador de saúde financeira da infraestrutura.
* **Recursos Ociosos:** Contagem total de instâncias subutilizadas.

## 5. Visualização
O dashboard utiliza um layout **Dark Mode**, facilitando a leitura de métricas críticas e destacando alertas de eficiência. Inclui segmentações por Período, Ambiente, Serviço e Status de Eficiência.