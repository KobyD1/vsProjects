import boto3
from botocore.client import Config



bucket = "demo-multiple-v1"  # cap. letters not allowed 


s3 = boto3.client(
    "s3",                                   # s3- which service to use at boto3 
    endpoint_url="http://127.0.0.1:9000",   # overwright on Amazone link 
    aws_access_key_id="admin",
    aws_secret_access_key="DemoPassword123",
    region_name="us-east-1",                    # region  -  needed in order to user Sig V4 
    config=Config(signature_version="s3v4"),   # current  last signature method  version 4 
)

buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]   # getting all buckets by list 

if bucket not in buckets:
    s3.create_bucket(Bucket=bucket)                
    print("Bucket created")
else:
    print("Bucket already exists")

objects = {
    "hello1.txt": "Hello MinIO 1",
    "hello2.txt": "Hello MinIO 2",
    "hello3.txt": "Hello MinIO 3"
}

for key, content in objects.items():
    s3.put_object(
        Bucket=bucket,
        Key=key,
        Body=content.encode("utf-8")
    )

response = s3.list_objects_v2(Bucket=bucket)


print("Objects:", [obj["Key"] for obj in response.get("Contents", [])])

for key in objects:
    data = s3.get_object(
        Bucket=bucket,
        Key=key
    )["Body"].read().decode("utf-8")

    print(f"{key}: {data}")