
from s3_utils import s3Utils


bucket = "demo-bucket1"
key = "hello1.txt"
s3_utils = s3Utils()
s3 = s3_utils.create_s3_client()

# Create original object
base_response = s3.put_object(Bucket=bucket,Key=key,Body=b"Hello Original")

   
# Save original version ID
base_version = base_response["VersionId"]

# Update object
updated_response = s3.put_object( Bucket=bucket,Key=key,Body=b"Hello Updated")
  
updated_version = updated_response["VersionId"]


# Read updated version
updated_object = s3.get_object( Bucket=bucket, Key=key,VersionId=updated_version)
   
updated_content = updated_object["Body"].read().decode("utf-8")


# Read original version
original_object = s3.get_object(Bucket=bucket,Key=key,VersionId=base_version)
original_content = original_object["Body"].read().decode("utf-8")


# Print results
print("Updated version:", updated_version)
print("Updated content:", updated_content)

print("------------------------")

print("Original version:", base_version)
print("Original content:", original_content)