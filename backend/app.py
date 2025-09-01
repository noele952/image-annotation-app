from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from s3_utils import list_images
from dynamo_utils import save_labels

app = FastAPI()

# Allow CORS from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production, set your frontend URL
    allow_methods=["*"],
    allow_headers=["*"]
)

LABEL_OPTIONS = ["Ripe", "Unripe", "Semi-Ripe", "Damaged"]

@app.get("/images")
def get_images():
    images = list_images()
    # attach labels list for frontend
    for img in images:
        img["labels"] = LABEL_OPTIONS
    return images

class LabelRequest(BaseModel):
    image_id: str
    selected_labels: list

@app.post("/save_labels")
def save_labels_endpoint(req: LabelRequest):
    save_labels(req.image_id, req.selected_labels)
    return {"status": "ok"}

