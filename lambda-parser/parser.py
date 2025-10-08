import boto3
import urllib


def lambda_handler(event, context):
    glue_client = boto3.client("glue")
    job_name = "IngestStockData"
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        key = urllib.parse.unquote_plus(record["s3"]["object"]["key"], encoding="utf-8")

        if not key.endswith(".run"):
            continue

        print(f"Iniciando Job ETL")

        response = glue_client.start_job_run(JobName=job_name)
        print(f"Iniciando execucao do Job: " + response["JobRunId"])
