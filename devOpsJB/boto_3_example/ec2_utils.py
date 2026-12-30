import boto3


class ec2Utils():

    def __init__(self):
        pass

    def create_ec2_client(self):
        ec2 = boto3.client(
            "ec2",
            endpoint_url="http://localhost:5000",
            aws_access_key_id="test",
            aws_secret_access_key="test1",
            region_name="us-east-1"
        )
        return ec2


    def change_instance_disk(self,ec2):

        volume = ec2.create_volume(AvailabilityZone="us-east-1a", Size=10, VolumeType="gp3")

        volume_id = volume["VolumeId"]

        # Resize volume
        ec2.modify_volume(
            VolumeId=volume_id,
            Size=30
        )

        response = ec2.describe_volumes(
            VolumeIds=[volume_id]
        )

        new_size = response["Volumes"][0]["Size"]

        print(f"New disk size: {new_size} GB")

    def create_ec2_instanse(self,ec2):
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
        return response 


    def get_instance_type(self,ec2,instance_id):
        response = ec2.describe_instances(
        InstanceIds=[instance_id]
    )
        instance = response["Reservations"][0]["Instances"][0]

        instance_type = instance["InstanceType"]

        print("Instance Type:", instance_type)
        return instance_type

    def get_disk_data(self,ec2,volume_id,new_size):
        volume = ec2.describe_volumes(VolumeIds=[volume_id])["Volumes"][0]
            
        print(" disk size:", volume["Size"], "GB")
        return volume["Size"]
   
