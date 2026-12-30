
import random
import boto3
from boto3.dynamodb.conditions import Attr, Key


table_name = f"table_dev_{random.randint(1000, 9999)}"
# create resouce of dynamodb 
table_resource = boto3.resource(
        "dynamodb",
        region_name="us-east-1",
        endpoint_url="http://localhost:8000",
        aws_access_key_id="localkey123",
        aws_secret_access_key="localsecret123",  #access key and secret are fake - even they define in run command 
    )

# create table and return object 
table = table_resource.create_table(
        TableName=table_name,
        KeySchema=[{"AttributeName": "user_id", "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": "user_id", "AttributeType": "S"}],   # only for the first (unique) value can be s,b,n  
        BillingMode="PAY_PER_REQUEST",    # can be also PROVISIONED
    )

table.wait_until_exists()

# add items  to table 
with table.batch_writer() as batch:
        batch.put_item(Item={"user_id": "u_1", "name": "Dana", "role": "QA"})
print(" Initial items written.")

for user_id in ("u_1", "u_2", "u_3","u201"):
    table.delete_item(Key={"user_id": user_id})
resp = table.scan()  # expensive action on production 
# print(" delete items completed .")
# table.delete()
# print(" delete table completed .")



print ("code end")