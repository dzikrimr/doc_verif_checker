from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import uuid, os, traceback
from src.evaluator import evaluate_vendor

app = FastAPI()
os.makedirs("temp", exist_ok=True)

@app.post("/evaluate_vendor")
async def eval_vendor(file: UploadFile = File(...)):
    try:
        tmp_path = f"temp/{uuid.uuid4().hex}_{file.filename}"
        with open(tmp_path, "wb") as f:
            f.write(await file.read())

        result = evaluate_vendor([tmp_path], {"namaVendor": "Testing", "npwp": "00.000.000.0-000.000"})
        os.remove(tmp_path)
        return result
    except Exception as e:
        traceback.print_exc()
        return JSONResponse({"error": str(e)}, status_code=500)
