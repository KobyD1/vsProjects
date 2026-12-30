import boto3


s3_resource = boto3.resource(
    "s3",
    endpoint_url="http://127.0.0.1:9000",
    aws_access_key_id="admin",
    aws_secret_access_key="DemoPassword123"
)



bucket = s3_resource.Bucket("demo-multiple")
bucket.objects.all()

# Delete all objects
bucket.objects.all().delete()

# Delete bucket
bucket.delete()