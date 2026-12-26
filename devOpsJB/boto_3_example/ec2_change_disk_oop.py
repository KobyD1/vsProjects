import boto3

from ec2_utils import ec2Utils


ec2_utils = ec2Utils()
ec2 = ec2_utils.create_ec2_client()
response = ec2_utils.create_ec2_instanse(ec2)
instance_id = response["Instances"][0]["InstanceId"]


response = ec2.describe_instances(  InstanceIds=[instance_id])
  

instance = response["Reservations"][0]["Instances"][0]

volume_id = instance["BlockDeviceMappings"][0]["Ebs"]["VolumeId"]


ec2_utils.get_disk_data(ec2,volume_id)
ec2.modify_volume(VolumeId=volume_id,Size=100)
    
    
ec2_utils.get_disk_data(ec2,volume_id)


