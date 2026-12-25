

from boto3_utils import boto3Utils


bucket = "demo-bucket1"
key = "hello1.txt"
url = "http://127.0.0.1:9000"

s3_utils = boto3Utils(url)
s3 = s3_utils.create_s3_client()

s3_utils.create_bucket_if_not_exist(s3,bucket)
# Enable versioning
# s3.put_bucket_versioning(Bucket=bucket,VersioningConfiguration={"Status": "Enabled"})

# Create original object
# Create original object
base_response = s3.put_object(
    Bucket=bucket,
    Key=key,
    Body=b"Hello Original"
)

# Get version ID
base_version = base_response["VersionId"]

# Read content of specific version
base_object = s3.get_object(Bucket=bucket,Key=key,VersionId=base_version)
    
base_content = base_object["Body"].read()

print(f"Base version: {base_version}")
print(f"Base content: {base_content}")

update_response = s3.put_object(
    Bucket=bucket,
    Key=key,
    Body=b"Hello Updated"
)
update_version = update_response["VersionId"]
update_object = s3.get_object(Bucket=bucket,Key=key,VersionId=update_version)
update_content = update_object["Body"].read()


print(f"Updated  version: {update_version}")
print(f"Updated content: {update_content}")

base_object = s3.get_object(Bucket=bucket,Key=key,VersionId=base_version)
    
base_content = base_object["Body"].read()

print(f"Base version_after_update: {base_version}")
print(f"Base content_after_update: {base_content}")




