import json
from .ocr import extract_text_from_pdf
from .gemma import ask_gemma

def evaluate_vendor(pdf_paths: list, vendor_meta: dict):
    all_text = ""
    for p in pdf_paths:
        try:
            all_text += extract_text_from_pdf(p) + "\n"
        except Exception as e:
            print("[Evaluator] OCR error:", e)

    prompt = f"""
    Evaluasi vendor berdasarkan dokumen berikut.

    Data vendor:
    {json.dumps(vendor_meta, ensure_ascii=False)}

    Hasil OCR dokumen:
    {all_text[:1500]}  # batasi panjang

    Putuskan apakah vendor layak disetujui atau ditolak.
    Jawab hanya dalam format JSON:
    {{ "decision": "approved/rejected", "reason": "alasan singkat max 25 kata" }}
    """

    resp = ask_gemma(prompt)
    try:
        return json.loads(resp)
    except:
        return {"decision": "rejected", "reason": "Gemma response invalid"}
