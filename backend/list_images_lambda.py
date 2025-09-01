import json
import boto3

s3 = boto3.client("s3")
BUCKET_NAME = "your-private-bucket"
URL_EXPIRATION = 3600

def list_images_lambda(event, context):
    objects = s3.list_objects_v2(Bucket=BUCKET_NAME).get("Contents", [])
    urls = [
        s3.generate_presigned_url(
            "get_object",
            Params={"Bucket": BUCKET_NAME, "Key": obj["Key"]},
            ExpiresIn=URL_EXPIRATION
        )
        for obj in objects
        if obj["Key"].lower().endswith((".jpg", ".jpeg", ".png", ".gif"))
    ]
    return {
        "statusCode": 200,
        "headers": {"Access-Control-Allow-Origin": "*"},
        "body": json.dumps({"images": urls})
    }
