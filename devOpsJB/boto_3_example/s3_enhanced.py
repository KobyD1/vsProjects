


import boto3

from s3_utils import s3Utils




s3_utils = s3Utils()
s3 = s3_utils.create_s3_client()
# bucket = "demo-bucket7"
# key = "hello1.txt"

# s3.create_bucket(Bucket=bucket)                # create bucket 
# s3.put_object(Bucket=bucket, Key=key, Body=b"Hello MinIO from boto4\n") 

s3_resource = s3_utils.create_resources()


bucket = s3_resource.Bucket("demo-bucket4")

# Delete all objects - must be done before delete 
bucket.objects.all().delete()

# Delete bucket
bucket.delete()

print ("code end")