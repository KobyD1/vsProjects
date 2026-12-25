
import boto3
from botocore.client import BaseClient, Config



class boto3Utils():

    def __init__(self,url) :
        self.endpoint_url=url
        self.aws_access_key_id="admin"
        self.aws_secret_access_key="DemoPassword123"


    def create_s3_client(self) -> BaseClient:
        """Create and return a configured S3 client."""

        s3 = boto3.client(
        "s3",                                   
        endpoint_url= self.endpoint_url,   
        aws_access_key_id= self.aws_access_key_id,
        aws_secret_access_key=self.aws_secret_access_key,
        region_name="us-east-1",                    
        config=Config(signature_version="s3v4"),   
        )
        return s3

    def create_bucket_if_not_exist(self, s3, bucket_name):
        if not bucket_name or not bucket_name.strip():
            raise ValueError("bucket_name must be a non-empty string")

        buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]   # getting all buckets by list 

        if bucket_name not in buckets:
            s3.create_bucket(Bucket=bucket_name)
            print(f"** Bucket '{bucket_name}' created **")
            return True

        print(f"** Bucket '{bucket_name}' already exists **")
        return False


        
    def create_resources(self):
        s3_resource = boto3.resource(
            "s3",
            endpoint_url="http://127.0.0.1:9000",
            aws_access_key_id="admin",
            aws_secret_access_key="DemoPassword123"
        )
        return s3_resource

