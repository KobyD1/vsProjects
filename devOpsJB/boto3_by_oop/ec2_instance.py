import boto3


ec2 = boto3.client(
    "ec2",
    endpoint_url="http://localhost:5000",
    aws_access_key_id="test",
    aws_secret_access_key="test1",
    region_name="us-east-1"
)

# 1. Create EC2 instance
print("Creating EC2 instance...")



response = ec2.run_instances(
    ImageId="ami-12345678",
    InstanceType="t2.micro",
    MinCount=1,
    MaxCount=1,
    TagSpecifications=[
        {
            "ResourceType": "instance",
            "Tags": [
                {"Key": "Name", "Value": "Student-Demo1"}
            ]
        }
    ]
)


instance_id = response["Instances"][0]["InstanceId"]
