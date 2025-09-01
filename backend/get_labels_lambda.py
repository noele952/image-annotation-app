import json
import boto3
from boto3.dynamodb.conditions import Key

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("ImageLabels")

def get_labels_lambda(event, context):
    body = json.loads(event.get("body", "{}"))
    image_id = body.get("image_id")

    response = table.query(
        KeyConditionExpression=Key("image_id").eq(image_id),
        ScanIndexForward=False,
        Limit=1
    )
    labels = response["Items"][0]["labels"] if response["Items"] else []

    return {
        "statusCode": 200,
        "headers": {"Access-Control-Allow-Origin": "*"},
        "body": json.dumps({"labels": labels})
    }
