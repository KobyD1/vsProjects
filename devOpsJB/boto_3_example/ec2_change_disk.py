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
    BlockDeviceMappings=[
        {
            "DeviceName": "/dev/sda1",
            "Ebs": {
                "VolumeSize": 8,
                "VolumeType": "gp2"
            }
        }
    ],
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

# 2. Get instance volume
instance = ec2.describe_instances(InstanceIds=[instance_id])["Reservations"][0]["Instances"][0]

volume_id = instance["BlockDeviceMappings"][0]["Ebs"]["VolumeId"]

# 3. Get current disk size
volume = ec2.describe_volumes(VolumeIds=[volume_id])["Volumes"][0]
size = volume["Size"]    


print("Old disk size:", volume["Size"], "GB")



# 4. Resize disk
ec2.modify_volume(VolumeId=volume_id,Size=30)




# 5. Get new disk size
volume = ec2.describe_volumes(
    VolumeIds=[volume_id]
)["Volumes"][0]

print("New disk size:", volume["Size"], "GB")