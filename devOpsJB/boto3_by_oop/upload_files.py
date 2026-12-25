

from pathlib import Path

from boto3_utils import boto3Utils


s3_utils = boto3Utils()
s3 = s3_utils.create_s3_client()

bucket = "demo-bucket7"

file_path = Path(__file__).parent / "bruteForceLogs.log"
key = "bruteForceLogs.log"

s3.upload_file(Filename=file_path,Bucket=bucket,Key=key)
  

print("File uploaded successfully")
