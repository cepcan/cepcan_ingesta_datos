from dotenv import load_dotenv
import os
load_dotenv()  # reads variables from a .env file and sets them in os.environ


import tomllib
import boto3
from botocore.client import Config
from pathlib import Path
import io
import pandas as pd

s3 = boto3.client(
 's3',
 endpoint_url=os.getenv("ENDPOINT_RUSTFS_URL"),
 aws_access_key_id=os.getenv("RUSTFS_ACCESS_KEY"),
 aws_secret_access_key=os.getenv("RUSTFS_SECRET_KEY"),
 config=Config(signature_version='s3v4'),
 region_name='us-east-1'
)

bucket_name = os.getenv("BUCKET_NAME")

with open("metadata/s3-row-data.toml", "rb") as f:
    data = tomllib.load(f)

# Upload File 
FP = Path('.')

s3.upload_file(
    str(FP / "datos" / data["aipnet"]["file_name"]), 
    bucket_name, 
    str(FP / data["aipnet"]["s3_prexif"] / data["aipnet"]["s3_filename"])
)

print('File uploaded.')

with pd.ExcelFile(FP / "datos" / data["aipnet"]["file_name"]) as xls:
    for sheet, sheet_fn in data["aipnet"]["sheets"].items():
        df = pd.read_excel(xls, sheet)
        with io.StringIO() as csv_buffer:
            df.to_csv(csv_buffer, index=False)

            response = s3.put_object(
                Bucket=bucket_name, 
                Key= str(FP / data["aipnet"]["s3_prexif"] / f"{sheet_fn}.csv"), 
                Body=csv_buffer.getvalue()
            )

            status = response.get("ResponseMetadata", {}).get("HTTPStatusCode")

            if status == 200:
                print(f"Successful {sheet_fn} S3 put_object response. Status - {status}")
            else:
                print(f"Unsuccessful {sheet_fn} S3 put_object response. Status - {status}")

