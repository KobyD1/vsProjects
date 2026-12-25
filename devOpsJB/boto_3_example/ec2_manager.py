import boto3
from botocore.exceptions import ClientError

ec2 = boto3.client(
    "ec2",
    endpoint_url="http://localhost:5000",
    region_name="us-east-1",
    aws_access_key_id="testing",
    aws_secret_access_key="testing"
)


def list_instances():
    response = ec2.describe_instances()

    found = False

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:
            found = True
            print(
                instance["InstanceId"],
                instance["InstanceType"],
                instance["State"]["Name"]
            )

    if not found:
        print("No instances found")


def create_instance():
    images = ec2.describe_images(Owners=["amazon"])

    if not images["Images"]:
        print("No AMIs available")
        return

    ami_id = images["Images"][0]["ImageId"]

    response = ec2.run_instances(
        ImageId=ami_id,
        MinCount=1,
        MaxCount=1,
        InstanceType="t3.micro"
    )

    instance_id = response["Instances"][0]["InstanceId"]

    print("Created:", instance_id)


def stop_instance():
    instance_id = input("Instance ID: ")

    ec2.stop_instances(
        InstanceIds=[instance_id]
    )

    print("Stop request sent")


def start_instance():
    instance_id = input("Instance ID: ")

    ec2.start_instances(
        InstanceIds=[instance_id]
    )

    print("Start request sent")


def terminate_instance():
    instance_id = input("Instance ID: ")

    ec2.terminate_instances(
        InstanceIds=[instance_id]
    )

    print("Terminate request sent")


while True:
    print("\nEC2 Manager")
    print("1. List instances")
    print("2. Create instance")
    print("3. Stop instance")
    print("4. Start instance")
    print("5. Terminate instance")
    print("6. Exit")

    choice = input("Choose: ")

    try:
        if choice == "1":
            list_instances()

        elif choice == "2":
            create_instance()

        elif choice == "3":
            stop_instance()

        elif choice == "4":
            start_instance()

        elif choice == "5":
            terminate_instance()

        elif choice == "6":
            break

        else:
            print("Invalid choice")

    except ClientError as error:
        print("AWS API error:", error.response["Error"]["Message"])