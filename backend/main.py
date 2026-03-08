
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from services.email_service import send_email
from ml_core import classify_post, generate_disaster_report, create_report_pdf

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(
    caption: str = Form(...),
    location: str = Form(...),
    reporter: str = Form(...),
    contact: str = Form(...),
    email: str = Form(...),
    notes: str = Form(...),
    image: UploadFile = File(...)
):

    result = classify_post(caption, image.file)

    if not result["is_disaster"]:
        return {"status":"no_disaster","message":"No disaster detected"}

    report = generate_disaster_report(result, location, reporter, contact, notes)

    pdf = create_report_pdf(report)

    send_email(email, pdf)

    return {
        "status":"alert_sent",
        "disaster_type":result["disaster_type"],
        "confidence":result["image_confidence"]
    }
