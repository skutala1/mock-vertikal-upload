from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI(title="Mock Vertikal Upload API")

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/v2/certificates/upload")
async def mock_upload(request: Request):
    """
    Accepts multipart/form-data that looks like:
      hiringClientId=6402
      projectInsuredIds[]=434796
      certificates[0][name]=insurance_certificate_2025.pdf
      certificates[0][file]=<pdf>

    We parse via request.form() to support arbitrary field names.
    Always returns HTTP 200 success for mocking.
    """
    form = await request.form()

    hiring_client_id = form.get("hiringClientId") or form.get("holderId")
    comments = form.get("comments")

    # Repeated array field
    try:
        project_insured_ids = form.getlist("projectInsuredIds[]")
    except Exception:
        project_insured_ids = []
        for k in form.keys():
            if str(k).startswith("projectInsuredIds"):
                v = form.get(k)
                if v:
                    project_insured_ids.append(str(v))

    # Certificate fields (index 0)
    cert_name = form.get("certificates[0][name]")
    cert_file = form.get("certificates[0][file]")

    file_received = cert_file is not None
    file_info = None

    if file_received:
        try:
            content = await cert_file.read()
            size = len(content)
            await cert_file.seek(0)
        except Exception:
            size = None

        file_info = {
            "fieldName": "certificates[0][file]",
            "originalName": getattr(cert_file, "filename", None),
            "contentType": getattr(cert_file, "content_type", None),
            "size": size
        }

    return JSONResponse(
        status_code=200,
        content={
            "success": True,
            "mock": True,
            "message": "Mock upload accepted.",
            "received": {
                "hiringClientId": hiring_client_id,
                "projectInsuredIds": project_insured_ids,
                "comments": comments,
                "certificateName": cert_name,
                "fileReceived": file_received,
                "fileInfo": file_info
            }
        }
    )
