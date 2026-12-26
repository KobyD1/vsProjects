
import boto3
import matplotlib.pyplot as plt

from moto import mock_aws
from datetime import datetime, timedelta, timezone


REGION = "us-east-1"
NAMESPACE = "Classroom/EC2"
METRIC_NAME = "CPUUtilization"


def create_client(service_name):
    """Create a boto3 client using fake credentials."""
    return boto3.client(
        service_name,
        region_name=REGION,
        aws_access_key_id="testing",
        aws_secret_access_key="testing"
    )


def run_demo():

    # Start simulated AWS environment
    with mock_aws():

        ec2 = create_client("ec2")
        cloudwatch = create_client("cloudwatch")

        # ----------------------------------
        # 1. Create a simulated EC2 instance
        # ----------------------------------

        response = ec2.run_instances(
            ImageId="ami-12c6146b",
            InstanceType="t2.micro",
            MinCount=1,
            MaxCount=1
        )

        instance_id = response["Instances"][0]["InstanceId"]

        print("EC2 Instance created:", instance_id)

        instance = ec2.describe_instances(
            InstanceIds=[instance_id]
        )["Reservations"][0]["Instances"][0]

        print("Instance state:", instance["State"]["Name"])

        # ----------------------------------
        # 2. Generate simulated CPU metrics
        # ----------------------------------

        cpu_samples = [
            5, 10, 15, 25, 45,
            65, 85, 95, 90, 70,
            50, 30, 15, 8
        ]

        base_time = datetime.now(timezone.utc).replace(
            second=0,
            microsecond=0
        )

        dimensions = [
            {
                "Name": "InstanceId",
                "Value": instance_id
            }
        ]

        metric_data = []

        for index, cpu in enumerate(cpu_samples):

            timestamp = base_time - timedelta(
                minutes=len(cpu_samples) - 1 - index
            )

            metric_data.append({
                "MetricName": METRIC_NAME,
                "Dimensions": dimensions,
                "Timestamp": timestamp,
                "Value": cpu,
                "Unit": "Percent"
            })

        # ----------------------------------
        # 3. Send metrics to CloudWatch
        # ----------------------------------

        cloudwatch.put_metric_data(
            Namespace=NAMESPACE,
            MetricData=metric_data
        )

        print("CPU metrics published to CloudWatch!")

        # ----------------------------------
        # 4. Create CloudWatch Alarm
        # ----------------------------------

        cloudwatch.put_metric_alarm(
            AlarmName="High-CPU-Demo",
            AlarmDescription="CPU exceeds 80 percent",
            Namespace=NAMESPACE,
            MetricName=METRIC_NAME,
            Dimensions=dimensions,
            Statistic="Average",
            Period=60,
            EvaluationPeriods=1,
            Threshold=80,
            ComparisonOperator="GreaterThanThreshold",
            ActionsEnabled=False
        )

        alarms = cloudwatch.describe_alarms(
            AlarmNames=["High-CPU-Demo"]
        )

        print(
            "Alarm created:",
            alarms["MetricAlarms"][0]["AlarmName"]
        )

        # ----------------------------------
        # 5. Retrieve metrics
        # ----------------------------------

        result = cloudwatch.get_metric_statistics(
            Namespace=NAMESPACE,
            MetricName=METRIC_NAME,
            Dimensions=dimensions,
            StartTime=base_time - timedelta(
                minutes=len(cpu_samples)
            ),
            EndTime=base_time + timedelta(minutes=1),
            Period=60,
            Statistics=["Average"]
        )

        datapoints = sorted(
            result["Datapoints"],
            key=lambda item: item["Timestamp"]
        )

        if not datapoints:
            raise RuntimeError("No metrics returned!")

        times = [
            point["Timestamp"]
            for point in datapoints
        ]

        cpu_values = [
            point["Average"]
            for point in datapoints
        ]

        # ----------------------------------
        # 6. Visualize CPU metrics
        # ----------------------------------

        plt.figure(figsize=(12, 6))

        plt.plot(
            times,
            cpu_values,
            marker="o",
            linewidth=2,
            label="CPU Utilization"
        )

        plt.axhline(
            y=80,
            linestyle="--",
            label="Alarm Threshold (80%)"
        )

        plt.fill_between(
            times,
            cpu_values,
            alpha=0.15
        )

        plt.title(
            f"EC2 CPU Monitoring - {instance_id}"
        )

        plt.xlabel("Time")
        plt.ylabel("CPU Usage (%)")

        plt.ylim(0, 105)
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.show()

        print("\nRetrieved CPU metrics:")

        for point in datapoints:
            print(
                point["Timestamp"].strftime("%H:%M"),
                f'{point["Average"]:.1f}%'
            )


if __name__ == "__main__":
    run_demo()
