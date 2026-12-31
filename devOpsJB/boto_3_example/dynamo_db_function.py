import boto3
from boto3.dynamodb.conditions import Key

# need to run 2 dockers before 
# docker run -d --name dynamodb-local -p 8000:8000 amazon/dynamodb-local:latest
# docker run -d --name dynamodb-admin -p 8001:8001 -e DYNAMO_ENDPOINT=http://host.docker.internal:8000 -e AWS_REGION=us-east-1 -e AWS_ACCESS_KEY_ID=localkey123 -e AWS_SECRET_ACCESS_KEY=localsecret123 aaronshaf/dynamodb-admin
user_ids = ["u_1","u_2","u_3"]

items = [
    {"user_id": user_ids[0], "name": "Dana", "role": "QA"},
    {"user_id": user_ids[1], "name": "John", "role": "DevOps"},
    {"user_id": user_ids[2], "name": "Jane", "role": "DevOps"},


]
table_name = "UsersDemo"

def get_dynamodb_resource():
    return boto3.resource(
        "dynamodb",
        region_name="us-east-1",
        endpoint_url="http://localhost:8000",
        aws_access_key_id="localkey123",
        aws_secret_access_key="localsecret123",  
    )


def create_table_if_not_exist(dynamodb, table_name):
    pages = dynamodb.meta.client.get_paginator("list_tables").paginate()
    table_names = [
        name
        for page in pages
        for name in page.get("TableNames", [])
    ]

    if table_name in table_names:
        print(f"Table '{table_name}' already exists.")
        return dynamodb.Table(table_name)

    table = dynamodb.create_table(
        TableName=table_name,
        KeySchema=[{"AttributeName": "user_id", "KeyType": "HASH"}],
        AttributeDefinitions=[{"AttributeName": "user_id", "AttributeType": "S"}],   # only for the first (unique) value can be s,b,n  
        BillingMode="PAY_PER_REQUEST",    # can be also PROVISIONED, only for sumulation 
    )
    table.wait_until_exists()
    print(f"Table '{table_name}' created.")
    return table



def write_items(dynamodb,items,table_name):
    table = dynamodb.Table(table_name)
    with table.batch_writer() as batch:
        for item in items : 
            batch.put_item(Item=item)
    print(" Initial items written.")



def delete_items(dynamodb,table_name,users):
    table = dynamodb.Table(table_name)
    for user_id in users:
        table.delete_item(Key={"user_id": user_id})
    resp = table.scan()
    print(" Items deleted. Remaining items:", resp["Items"])


def get_item_no_scan (dynamodb,table_name,key , value):
    table = dynamodb.Table(table_name)
    response = table.get_item(Key={key: value})
        

    if "Item" in response:
        print(f"Item found ={response["Item"]}")
    else:
        print("Item not found")

    return response["Item"]

db = get_dynamodb_resource()
create_table_if_not_exist(db,table_name)

write_items(db,items,table_name)
item= get_item_no_scan(db,table_name,"user_id","u_2")
# delete_items(db,table_name,user_ids)
print ("end Code")