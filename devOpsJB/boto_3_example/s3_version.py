from s3_utils import s3Utils


bucket = "demo-bucket1"
key = "hello1.txt"
s3_utils = s3Utils()

s3 = s3_utils.create_s3_client()

# Check if bucket exists
buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]
if bucket not in buckets:
    s3.create_bucket(Bucket=bucket)
    print("Bucket created")
else:
    print("Bucket already exists")

# Enable versioning
s3.put_bucket_versioning(Bucket=bucket,VersioningConfiguration={"Status": "Enabled"})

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
    
base_content = base_object["Body"].read().decode("utf-8")

print(f"Base version: {base_version}")
print(f"Base content: {base_content}")
