from fastapi import FastAPI, File, Form, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from bs4 import BeautifulSoup
import httpx
import json

app = FastAPI()

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Load templates
templates = Jinja2Templates(directory="templates")

WEBHOOK_URL = "http://localhost:5678/webhook/4d100123-dc2b-4bce-8279-ee0bfcc9bb7b"


@app.get("/", response_class=HTMLResponse)
async def serve_home(request: Request):
    return templates.TemplateResponse("summarize-youtube.html", {"request": request})

@app.get("/success", response_class=HTMLResponse)
async def success_page(request: Request):
    return templates.TemplateResponse(
        "summarize-youtube.html", 
        {"request": request, "message": "Application submitted successfully"}
    )
    
@app.post("/submit")
async def submit_form(file: UploadFile = File(...), location: str = Form(...)):
    try:
        # Read file content asynchronously
        file_content = await file.read()
        files = {
            "file": (file.filename, file_content, file.content_type)
        }
        data = {"location": location}

        # Use httpx for non-blocking request
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(WEBHOOK_URL, files=files, data=data)

        extracted_html = None
        payload = None

        # Try JSON parsing
        try:
            payload = response.json()
        except Exception:
            try:
                payload = json.loads(response.text)
            except Exception:
                payload = None

        if isinstance(payload, list):
            first_item = payload[0] if payload else {}
            if isinstance(first_item, dict):
                extracted_html = (
                    first_item.get("html")
                    or first_item.get("body")
                    or (first_item.get("json") or {}).get("body")
                    or (first_item.get("data") or {}).get("html")
                    or (first_item.get("data") or {}).get("body")
                )
        elif isinstance(payload, dict):
            extracted_html = (
                payload.get("html")
                or payload.get("body")
                or (payload.get("json") or {}).get("body")
                or (payload.get("data") or {}).get("html")
                or (payload.get("data") or {}).get("body")
            )

        # Fallback: if HTML response
        if not extracted_html and "text/html" in (response.headers.get("Content-Type") or "").lower():
            extracted_html = response.text

        # Last fallback
        if not extracted_html and isinstance(response.text, str):
            extracted_html = response.text

        return {"status": "success", "html": extracted_html or ""}
    except Exception as e:
        return {"status": "error", "message": str(e)}


@app.post("/scrap")
async def scrap(request: Request):
    try:
        url = "https://www.kisworks.com/career"
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.get(url)
            response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract section with class 'career-detail'
        section = soup.find('section', class_='career-detail')
        section_html = str(section) if section else "<p>No section found</p>"

        return HTMLResponse(content=section_html)

    except Exception as e:
        return {"status": "error", "message": str(e)}
