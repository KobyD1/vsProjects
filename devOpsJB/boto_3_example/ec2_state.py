
# docker run -d --name moto -p 5000:5000 motoserver/moto:latest 
# docker run -d --name stackport -p 8080:8080 -e AWS_ENDPOINT_URL=http://host.docker.internal:5000 -e AWS_ACCESS_KEY_ID=test -e AWS_SECRET_ACCESS_KEY=test davireis/stackport:latest

# docker stats demo-server    - check for docker status 
# watch all running at http://localhost:8080/

# or http://localhost:8080/resources/ec2
import boto3

# Connect to local Moto server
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

print("Created:", instance_id)


# 2. Check instance status
def show_status():
    response = ec2.describe_instances(
        InstanceIds=[instance_id]
    )

    instance = response["Reservations"][0]["Instances"][0]

    print("Instance:", instance_id)
    print("State:", instance["State"]["Name"])


show_status()


# 3. Stop instance
input("\nPress ENTER to STOP instance...")

ec2.stop_instances(InstanceIds=[instance_id])
    


show_status()


# 4. Start instance
input("\nPress ENTER to START instance...")

ec2.start_instances(
    InstanceIds=[instance_id]
)

show_status()


# 5. Terminate EC2 instance
input("\nPress ENTER to TERMINATE instance...")

ec2.terminate_instances(
    InstanceIds=[instance_id]
)

show_status()