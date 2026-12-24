import boto3
from botocore.client import Config



class s3Utils():
    def __init__(self):
        pass

    def create_s3_client(self):
        s3 = boto3.client(
        "s3",                                   
        endpoint_url="http://127.0.0.1:9000",  
        aws_access_key_id="admin",
        aws_secret_access_key="DemoPassword123",
        region_name="us-east-1",                    
        config=Config(signature_version="s3v4"),   
        )

        return s3

    
    def create_resources(self):
        s3_resource = boto3.resource(
            "s3",
            endpoint_url="http://127.0.0.1:9000",
            aws_access_key_id="admin",
            aws_secret_access_key="DemoPassword123"
        )
        return s3_resource


