
import random
import boto3
from boto3.dynamodb.conditions import Attr, Key


table_name = f"table_hr_{random.randint(1000, 9999)}"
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
        for i in range (5):
            batch.put_item(Item={"user_id": f"u_{i}", "name": f"Dana_{i}", "role": "QA","position":"Employee"})
print(" Initial items written.")




resp = table.scan(
    FilterExpression=Attr("name").contains("Dana") & Attr("role").eq("QA")
)
print(f"**** totaly found {len(resp.get('Items', []))} items ****")

print("Filtered items:", resp.get("Items", []))

from boto3.dynamodb.conditions import Attr

response = table.scan(
    FilterExpression=Attr("role").eq("QA"),
    ProjectionExpression="user_id, #n, #r",
    ExpressionAttributeNames={"#n": "name", "#r": "role"},
)
print ("--------------------")
for item in response.get("Items", []):
    print(item)


print ("code end")