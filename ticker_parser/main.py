import ibovespa
import finance_engine

if __name__ == '__main__':
    data = finance_engine.fetch_data(ibovespa.ativos_ibovespa)
    data.to_parquet('ibovespa_data.parquet')