
import boto3

from boto3_utils import boto3Utils




url = "http://127.0.0.1:9000"

s3_utils = boto3Utils(url)
s3 = s3_utils.create_s3_client()
bucket_pattern = "demo-bucket7"
s3_utils.create_bucket_if_not_exist(s3,bucket_pattern)


s3_resource = boto3.resource(
    "s3",
    endpoint_url=url,
    aws_access_key_id="admin",
    aws_secret_access_key="DemoPassword123"
)

bucket = s3_resource.Bucket(bucket_pattern)

# Delete all objects - must be done before delete 
bucket.objects.all().delete()

# Delete bucket
bucket.delete()

print ("code end")