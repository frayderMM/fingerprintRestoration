from fastapi import APIRouter, File, UploadFile
from app.services.inference import InferenceService

router = APIRouter()

inference_service = InferenceService()

@router.post("/reconstruct")
async def reconstruct_fingerprint(file: UploadFile = File(...)):
    # Process the uploaded file
    result = await inference_service.reconstruct(file)
    return {"reconstructed_image": result}