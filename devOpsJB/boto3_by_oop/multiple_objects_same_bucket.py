



from boto3_utils import boto3Utils

bucket= "bucketv7"
boto_utils = boto3Utils()
s3 = boto_utils.create_s3_client()
boto_utils.create_bucket_if_not_exist(s3,bucket)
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