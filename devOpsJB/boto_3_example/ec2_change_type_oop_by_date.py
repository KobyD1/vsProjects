

from datetime import datetime
from ec2_utils import ec2Utils


month_to_change= 12
value_to_change = "t2.large"

ec2_utils = ec2Utils()
ec2 = ec2_utils.create_ec2_client()
response = ec2_utils.create_ec2_instanse(ec2)


instance_id = response["Instances"][0]["InstanceId"]

ec2_utils.get_instance_type (ec2,instance_id)

if datetime.now().month == month_to_change:
    print (f"current month is {month_to_change} Modify instance type to {value_to_change} ")
    ec2.modify_instance_attribute(
        InstanceId=instance_id,
        InstanceType={
            "Value": value_to_change
        }
    )

ec2_utils.get_instance_type (ec2,instance_id)
