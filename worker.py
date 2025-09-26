import firebase_admin
from firebase_admin import credentials, firestore, storage
import os, tempfile, time
from urllib.parse import unquote
from src.evaluator import evaluate_vendor

cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred, {
    "storageBucket": os.environ.get("FIREBASE_BUCKET")
})
db = firestore.client()
bucket = storage.bucket()

COL = "vendor_registrations"

def download_from_url(url: str) -> str:
    if "/o/" in url:
        obj = unquote(url.split("/o/")[1].split("?")[0])
        blob = bucket.blob(obj)
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
        blob.download_to_filename(tmp.name)
        tmp.close()
        return tmp.name
    return None

def process_new(doc_id, data):
    files = []
    for key in ["dokumenAdminUrl","dokumenLegalUrl","dokumenTeknikalUrl","dokumenFinansialUrl"]:
        if data.get(key):
            f = download_from_url(data[key])
            if f: files.append(f)

    result = evaluate_vendor(files, {"namaVendor": data.get("namaVendor"), "npwp": data.get("noNpwpVendor")})
    db.collection(COL).document(doc_id).update({
        "status": result.get("decision","rejected"),
        "aiReason": result.get("reason","")
    })

    for f in files: os.remove(f)

def listener(col_snapshot, changes, read_time):
    for doc in col_snapshot:
        data = doc.to_dict()
        if data.get("status") == "pending":
            print("[Worker] Processing", doc.id)
            process_new(doc.id, data)

if __name__ == "__main__":
    print("🔥 Listening Firestore vendor_registrations...")
    db.collection(COL).on_snapshot(listener)
    while True:
        time.sleep(60)
