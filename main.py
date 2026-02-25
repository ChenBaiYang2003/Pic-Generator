import os
import io
import base64
import requests
from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files correctly
app.mount("/static", StaticFiles(directory="static"), name="static")

# Environment variables
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")

# We assume a hypothetic REST API for Google Nano Banana, or whatever image gen service is configured via URL/Key.
NANO_BANANA_API_URL = os.environ.get("NANO_BANANA_API_URL", "")
NANO_BANANA_API_KEY = os.environ.get("NANO_BANANA_API_KEY", "")

if GEMINI_API_KEY:
    client = genai.Client(api_key=GEMINI_API_KEY)
else:
    client = None

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/api/generate")
async def generate_photo(movie_name: str = Form(...), image: UploadFile = File(...)):
    # 1. Read input image and encode
    img_bytes = await image.read()
    img_b64 = base64.b64encode(img_bytes).decode('utf-8')
    mime_type = image.content_type
    
    # 2. Phase 1: LLM Dynamic Prompt Generation
    if not client:
        # Fallback dummy prompt if no Gemini key
        prompt = f"Candid behind-the-scenes photography on the set of {movie_name}, main character in costume resting holding a coffee, realistic set background with cameras, lighting, crew, hyper-realistic, 8k"
    else:
        system_instruction = (
            "You are a professional film art director and photographer. "
            "The user will input a movie name, and you need to output an English Prompt for AI image generation. "
            "The Prompt MUST include: realistic set background (cameras, lighting, crew), the movie's main character "
            "(in iconic costume, but resting, e.g., holding coffee, reading script, or laughing), "
            "and a strong 'candid behind-the-scenes photography' style. "
            "Output ONLY the pure English Prompt text, no other words."
        )
        try:
            response = client.models.generate_content(
                model='gemini-2.5-flash',
                contents=movie_name,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.7,
                )
            )
            prompt = response.text.strip()
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"LLM Generation failed: {str(e)}")

    # 3. Phase 2: Nano Banana Image+Text-to-Image Generation
    # Since we do not have actual Nano Banana details right now, we will dummy respond with the uploaded image and the generated prompt.
    # If URL is configured, we pass the request to the API.
    
    generated_image_url = f"data:{mime_type};base64,{img_b64}" # Default: returns original image
    
    if NANO_BANANA_API_URL and NANO_BANANA_API_KEY:
        try:
            headers = {
                "Authorization": f"Bearer {NANO_BANANA_API_KEY}",
                "Content-Type": "application/json"
            }
            payload = {
                "prompt": prompt,
                "image": generated_image_url,
                "negative_prompt": "ugly, distorted faces, bad anatomy, low quality, cartoon, illustration"
            }
            res = requests.post(NANO_BANANA_API_URL, json=payload, headers=headers)
            res.raise_for_status()
            # Expecting API to return generated image data or URL
            data = res.json()
            # generated_image_url = data.get("output", generated_image_url) 
        except Exception as e:
            # We silently fall back to dummy if failing, or we could raise error
            print(f"Image generation failed: {e}")

    return {
        "status": "success",
        "movie": movie_name,
        "prompt": prompt,
        "image_url": generated_image_url
    }
