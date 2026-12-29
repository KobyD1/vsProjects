


from ec2_utils import ec2Utils


ec2_utils = ec2Utils()
ec2 = ec2_utils.create_ec2_client()
response = ec2_utils.create_ec2_instanse(ec2)


instance_id = response["Instances"][0]["InstanceId"]

ec2_utils.get_instance_type (ec2,instance_id)

ec2.modify_instance_attribute(
    InstanceId=instance_id,
    InstanceType={
        "Value": "t2.medium"
    }
)

ec2_utils.get_instance_type (ec2,instance_id)
ec2.stop_instance(InstanceIds=instance_id)
ec2.start_instance(InstanceIds=instance_id)
ec2.terminate_instance(InstanceIds=instance_id)

