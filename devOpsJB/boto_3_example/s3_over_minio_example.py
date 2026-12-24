
# By Docker 
# running docker desktop 
# docker volume create minio-data
# docker run -d --name minio -p 127.0.0.1:9000:9000 -p 127.0.0.1:9001:9001 -e MINIO_ROOT_USER=admin -e MINIO_ROOT_PASSWORD=DemoPassword123 -v minio-data:/data sourcemation/minio:latest server /data --console-address ":9001"
# docker start minio
# the docker will open at 127.0.0.1:9001


import boto3
from botocore.client import Config

s3 = boto3.client(
    "s3",                                   # s3- which service to use at boto3 
    endpoint_url="http://127.0.0.1:9000",   # simulate  on Amazone link 
    aws_access_key_id="admin",
    aws_secret_access_key="DemoPassword123",
    region_name="us-east-1",                    # region  -  needed in order to user Sig V4 
    config=Config(signature_version="s3v4"),   # current  last signature method  version 4 
)

bucket = "demo-bucket4"
key = "hello1.txt"

s3.create_bucket(Bucket=bucket)                # create bucket 
s3.put_object(Bucket=bucket, Key=key, Body=b"Hello MinIO from boto4\n")  #add object into bucket 


objs = s3.list_objects_v2(Bucket=bucket).get("Contents", [])      # getting all objects into 
print("Objects:", [o["Key"] for o in objs])

data = s3.get_object(Bucket=bucket, Key=key)["Body"].read().decode()
print("Content:", data.strip())
