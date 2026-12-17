from dotenv import load_dotenv
import os
load_dotenv()  # reads variables from a .env file and sets them in os.environ


import tomllib
import boto3
from botocore.client import Config
from pathlib import Path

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