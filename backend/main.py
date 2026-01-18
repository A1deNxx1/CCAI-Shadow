from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import sys
import os
import json
import asyncio

# Import ai_service from backend package
from backend import ai_service

app = FastAPI(title="Shadow Stories API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/process-shadow")
async def process_shadow(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # Read file bytes
    content = await file.read()
    
    # Step 1: Structured AI Reasoning (shadow parsing, concept proposal, image prompt, story outline)
    reasoning = ai_service.analyze_shadow_structured(content, mime_type=file.content_type)
    
    # Step 2: Get description from selected concept
    if reasoning and "concept_proposal" in reasoning:
        selected_idx = reasoning["concept_proposal"].get("selected", 0)
        candidates = reasoning["concept_proposal"].get("candidates", [])
        if candidates and selected_idx < len(candidates):
            description = candidates[selected_idx]["name"] + " - " + candidates[selected_idx]["reason"]
        else:
            description = ai_service.analyze_shadow_image(content, mime_type=file.content_type)
    else:
        description = ai_service.analyze_shadow_image(content, mime_type=file.content_type)
    
    # Step 3: Generate Story based on the structured outline
    story = ai_service.generate_story(description)

    # Step 4: Generate Illustration using the structured image prompt
    if reasoning and "image_prompt" in reasoning:
        # Override with structured prompt
        image_prompt_data = reasoning["image_prompt"]
        full_prompt = f"{image_prompt_data['prompt']}. Style: {image_prompt_data['style']}"
        image_bytes = ai_service.generate_illustration(full_prompt, content)
    else:
        image_bytes = ai_service.generate_illustration(description, content)
    
    image_b64 = None
    if image_bytes:
        import base64
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')
    
    response_data = {
        "description": description,
        "story": story,
        "image": image_b64,
        "reasoning": reasoning,  # Full structured reasoning
        "steps": [
            "Received image",
            "Analyzed shadow contours",
            "Generated concept proposals",
            "Created image prompt",
            "Outlined story structure",
            "Generated illustration",
            "Crafted final story"
        ]
    }
    
    return response_data


@app.post("/process-shadow-stream")
async def process_shadow_stream(file: UploadFile = File(...)):
    """
    SSE streaming endpoint for real-time AI reasoning updates.
    Each stage is sent as a separate Server-Sent Event.
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    content = await file.read()
    mime_type = file.content_type
    
    async def generate_events():
        import base64
        
        # Stage 1: Shadow Parsing
        yield f"event: stage\ndata: {json.dumps({'stage': 'shadow_parsing', 'status': 'processing'})}\n\n"
        await asyncio.sleep(0.1)  # Allow client to receive
        
        reasoning = ai_service.analyze_shadow_structured(content, mime_type=mime_type)
        
        if reasoning:
            # Send shadow_parsing result
            yield f"event: stage\ndata: {json.dumps({'stage': 'shadow_parsing', 'status': 'complete', 'data': reasoning.get('shadow_parsing', {})})}\n\n"
            await asyncio.sleep(0.1)
            
            # Send concept_proposal result
            yield f"event: stage\ndata: {json.dumps({'stage': 'concept_proposal', 'status': 'complete', 'data': reasoning.get('concept_proposal', {})})}\n\n"
            await asyncio.sleep(0.1)
            
            # Send image_prompt result
            yield f"event: stage\ndata: {json.dumps({'stage': 'image_prompt', 'status': 'complete', 'data': reasoning.get('image_prompt', {})})}\n\n"
            await asyncio.sleep(0.1)
            
            # Send story_outline result
            yield f"event: stage\ndata: {json.dumps({'stage': 'story_outline', 'status': 'complete', 'data': reasoning.get('story_outline', {})})}\n\n"
            await asyncio.sleep(0.1)
        
        # Get description for story/image generation
        description = "A mysterious creature"
        if reasoning and "concept_proposal" in reasoning:
            selected_idx = reasoning["concept_proposal"].get("selected", 0)
            candidates = reasoning["concept_proposal"].get("candidates", [])
            if candidates and selected_idx < len(candidates):
                description = candidates[selected_idx]["name"] + " - " + candidates[selected_idx]["reason"]
        
        # Stage 5: Generate Story
        yield f"event: stage\ndata: {json.dumps({'stage': 'story', 'status': 'processing'})}\n\n"
        await asyncio.sleep(0.1)
        
        story = ai_service.generate_story(description)
        yield f"event: stage\ndata: {json.dumps({'stage': 'story', 'status': 'complete', 'data': story})}\n\n"
        await asyncio.sleep(0.1)
        
        # Stage 6: Generate Image
        yield f"event: stage\ndata: {json.dumps({'stage': 'image', 'status': 'processing'})}\n\n"
        await asyncio.sleep(0.1)
        
        if reasoning and "image_prompt" in reasoning:
            image_prompt_data = reasoning["image_prompt"]
            full_prompt = f"{image_prompt_data['prompt']}. Style: {image_prompt_data['style']}"
            image_bytes = ai_service.generate_illustration(full_prompt, content)
        else:
            image_bytes = ai_service.generate_illustration(description, content)
        
        image_b64 = None
        if image_bytes:
            image_b64 = base64.b64encode(image_bytes).decode('utf-8')
        
        yield f"event: stage\ndata: {json.dumps({'stage': 'image', 'status': 'complete', 'data': image_b64})}\n\n"
        
        # Final completion event
        yield f"event: complete\ndata: {json.dumps({'status': 'done'})}\n\n"
    
    return StreamingResponse(
        generate_events(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"
        }
    )


@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Shadow Stories API is running"}
