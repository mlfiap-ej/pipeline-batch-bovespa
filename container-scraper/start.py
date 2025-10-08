import os

import boto3
import yfinance as yf

from datetime import datetime

S3_BUCKET = 'fiapmlet'
S3_TARGET = ''

LOCAL_TARGET_PATH = '/tmp/step01/rawdata/'

def handler(event, context):

    # todos os tickers do ibovespa
    with open('carteira_ibov.txt', 'r') as f:
        tickers = f.read().splitlines()
    all_tickers = " ".join(tickers)

    df = yf.download(
        all_tickers, 
        start='2025-01-01', 
        end='2025-09-30', 
        interval="1d", 
        multi_level_index=False, 
        group_by='ticker', 
        rounding=True
    )

    df_cleaned = df.stack(level=[0]).reset_index()
    df_cleaned['data_operacao'] = df_cleaned['Date'].astype(str)
    df_cleaned['Date'] = df_cleaned['Date'].astype(str)
    df_cleaned['Volume'] = df_cleaned['Volume'].astype(float)
    df_cleaned.to_parquet(LOCAL_TARGET_PATH, engine='pyarrow', partition_cols=['Date'])

    s3 = boto3.client('s3')
    for root, directories, files in os.walk(LOCAL_TARGET_PATH):
        for f in files:
            if f.endswith('.parquet'):
                local_path = os.path.join(root, f)
                s3_path = os.path.relpath(local_path, LOCAL_TARGET_PATH)
                s3.upload_file(local_path, S3_BUCKET, f'rawdata/{s3_path}')

    s3.put_object(
        Body=datetime.now().strftime('%Y-%m-%d %H:%M:%S').encode(), 
        Bucket=S3_BUCKET, 
        Key=f'{S3_TARGET}/step01/.run'
    )
