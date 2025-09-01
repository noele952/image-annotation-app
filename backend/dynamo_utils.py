import boto3
import os
from datetime import datetime

DYNAMO_TABLE = os.getenv("DYNAMO_TABLE", "ImageLabels")
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(DYNAMO_TABLE)

def save_labels(image_id, labels):
    table.put_item(
        Item={
            "image_id": image_id,
            "labels": labels,
            "timestamp": datetime.utcnow().isoformat()
        }
    )
