import boto3

from ec2_utils import ec2Utils


ec2_utils = ec2Utils()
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
                {"Key": "Name", "Value": "Student-Demo"}
            ]
        }
    ]
)


instance_id = response["Instances"][0]["InstanceId"]
ec2_utils.get_instance_type(ec2,instance_id)

# 
# ec2_utils.get_instance_type (instance_id,ec2)

ec2.modify_instance_attribute(
    InstanceId=instance_id,
    InstanceType={
        "Value": "t2.medium"
    }
)

ec2_utils.get_instance_type(ec2,instance_id)

# instance value = t2.micro , t2.medium  , t2.nano , t2.small , t2.large , t2.xlarge