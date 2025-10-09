# Fase 02

## Funções 

`container-scraper` - busca os dados do ibovespa no yfinance, transformar em `.parquet` e cópia para o S3

`lambda-parser` - recebe o gatilho do S3 para início do job
