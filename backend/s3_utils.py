import boto3
import os

BUCKET_NAME = os.getenv("S3_BUCKET", "your-bucket-name")
URL_EXPIRATION = 3600  # seconds

s3 = boto3.client("s3")

def list_images():
    """Return a list of image objects with pre-signed URLs."""
    objects = s3.list_objects_v2(Bucket=BUCKET_NAME).get("Contents", [])
    images = []
    for obj in objects:
        if obj["Key"].lower().endswith((".jpg", ".png", ".jpeg")):
            url = s3.generate_presigned_url(
                "get_object",
                Params={"Bucket": BUCKET_NAME, "Key": obj["Key"]},
                ExpiresIn=URL_EXPIRATION
            )
            images.append({"image_id": obj["Key"], "url": url})
    return images
