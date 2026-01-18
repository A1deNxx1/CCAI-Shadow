import os
import io
import base64
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# API Configuration
api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    print("Warning: OPENAI_API_KEY not found in environment variables.")

client = OpenAI(api_key=api_key)


# Style guide for the output
STYLE_CONTEXT = "The style is bright, cute, friendly, colorful cartoon style (like Doraemon, Pokemon, or Studio Ghibli). Sunny atmosphere, vibrant colors, clear outlines, happy mood, white or bright background. No dark or scary elements."

def analyze_shadow_image(image_bytes: bytes, mime_type: str = "image/jpeg") -> str:
    """
    Analyzes a shadow image using GPT-4 Vision to describe what it looks like.
    """
    try:
        # Convert bytes to base64 for OpenAI API
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')
        image_url = f"data:{mime_type};base64,{image_b64}"
        
        prompt = f"""
       Carefully observe the silhouette in the image.

Do NOT describe it as a shadow, a hand, or a wall projection.

Instead, treat the silhouette as the true physical outline of a creature, character, or object.

Your description MUST closely match the shape:
- The overall posture
- The direction it is facing
- The size and position of any protrusions
- The main body mass and extensions

Invent details ONLY within this outline.
Do not change the silhouette’s structure.

Use pareidolia to imagine what this shape could represent, 
but keep the form consistent with the silhouette.

If the shape is abstract, invent a species or object that naturally fits this form.

Describe:
1) Its appearance (based on the silhouette)
2) Its mood
3) One unique physical feature that matches the outline

Return ONLY the creative description.
Example:
"A squat, wide-bodied forest creature with two stubby horns and a curved tail, standing firmly like a moss-covered statue."

        """
        
        response = client.chat.completions.create(
            model="gpt-4o",  # GPT-4 with vision
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {"url": image_url}
                        }
                    ]
                }
            ],
            max_tokens=300
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error in analyze_shadow_image: {e}")
        import traceback
        traceback.print_exc()
        return "A mysterious shapeshifter form waiting to reveal its true nature."

def generate_illustration(description: str, original_image_bytes: bytes) -> bytes:
    """
    Generates an image using DALL-E 3 generation (not edit, as edit is problematic).
    Returns image bytes (PNG) or None if failed.
    """
    try:
        # Create a concise prompt (max 4000 chars for DALL-E 3)
        short_description = description[:300] if len(description) > 300 else description
        full_prompt = f"""
        A cute, bright cartoon illustration of: {short_description}.
        STRICT REQUIREMENT: Follow the silhouette shape closely.
        
        Style: Kid-friendly cartoon, classic anime (Doraemon style), Studio Ghibli suitable for children.
        Colors: Bright, vibrant, sunny, pastel palette.
        Background: Simple, bright, outdoor or magical setting (no dark backgrounds).
        Mood: Happy, playful, friendly, whimsical.
        Quality: High quality digital art, clean lines.
        """
        
        print(f"DEBUG: Image Generation Prompt ({len(full_prompt)} chars): {full_prompt}")
        
        # Use DALL-E 3 generation instead of edit (more reliable)
        response = client.images.generate(
            model="dall-e-3",
            prompt=full_prompt,
            n=1,
            size="1024x1024",
            quality="standard",
            response_format="b64_json"
        )
        
        # Get base64 image and convert to bytes
        image_b64 = response.data[0].b64_json
        image_bytes = base64.b64decode(image_b64)
        
        return image_bytes
            
    except Exception as e:
        print(f"Error in generate_illustration: {e}")
        import traceback
        traceback.print_exc()
        return None


def generate_story(description: str) -> str:
    """
    Generates a short story based on the shadow description using GPT-4.
    """
    try:
        prompt = f"""
        Write a short children's story (about 150-200 words) featuring this character: {description}.
        
        **Style & Tone**: 
        Write in the classic style of **Hans Christian Andersen** or **Grimm's Fairy Tales**. 
        Use timeless language (e.g., "Once upon a time...", "In a kingdom far away..."), a gentle narrative voice, and a touch of wonder.
        
        **Audience**: 
        Children. Keep it engaging, magical, and warm. Avoid purely dark themes, but capture the classic fairy tale atmosphere.
        
        **Requirements**:
        1. Give the character a whimsical, fitting name.
        2. Create a complete little plot: a wish, a journey, or a discovery.
        3. End with a meaningful or happy resolution.
        """
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a master storyteller who writes enchanting fairy tales for children."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=400
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error in generate_story: {e}")
        import traceback
        traceback.print_exc()
        return "Once upon a time, a shadow appeared, but the storyteller was sleeping."


def analyze_shadow_structured(image_bytes: bytes, mime_type: str = "image/jpeg") -> dict:
    """
    Performs structured AI reasoning on a shadow image.
    Returns a dictionary with 5 stages: shadow_parsing, concept_proposal, image_prompt, story_outline.
    """
    import json
    
    try:
        image_b64 = base64.b64encode(image_bytes).decode('utf-8')
        image_url = f"data:{mime_type};base64,{image_b64}"
        
        prompt = """Analyze this shadow/silhouette image and provide a structured creative interpretation.

Return a valid JSON object with EXACTLY this structure (no markdown, just JSON):
{
  "shadow_parsing": {
    "contour_features": ["list of 3-5 distinct shape features like ears, tail, horns, wings"],
    "geometric_shape": "overall shape description (e.g., rounded body with extensions)",
    "emotional_association": "mood/feeling the shape evokes (e.g., curious, playful, mysterious)"
  },
  "concept_proposal": {
    "candidates": [
      {"name": "Character/creature name 1", "reason": "Why this matches the silhouette"},
      {"name": "Character/creature name 2", "reason": "Why this matches the silhouette"},
      {"name": "Character/creature name 3", "reason": "Why this matches the silhouette"}
    ],
    "selected": 0,
    "selection_reason": "Why this candidate best matches the silhouette contours"
  },
  "image_prompt": {
    "prompt": "Detailed prompt for generating a cute cartoon illustration based on the selected concept",
    "negative_prompt": "dark, scary, realistic, photographic, horror, violent",
    "style": "Studio Ghibli, Doraemon, bright colors, children's book illustration"
  },
  "story_outline": {
    "beginning": "How the story starts - setting and character introduction",
    "development": "The journey or challenge the character faces",
    "climax": "The turning point or main event",
    "resolution": "How everything resolves happily",
    "moral": "A one-sentence lesson or message"
  }
}

Be creative and imaginative! Treat the silhouette as a real creature/character, not as a hand shadow."""

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {"type": "image_url", "image_url": {"url": image_url}}
                    ]
                }
            ],
            max_tokens=1500
        )
        
        result_text = response.choices[0].message.content.strip()
        
        # Try to parse JSON from response
        # Handle case where response might have markdown code blocks
        if result_text.startswith("```"):
            result_text = result_text.split("```")[1]
            if result_text.startswith("json"):
                result_text = result_text[4:]
        
        reasoning = json.loads(result_text)
        return reasoning
        
    except json.JSONDecodeError as e:
        print(f"JSON parse error in analyze_shadow_structured: {e}")
        print(f"Raw response: {result_text}")
        # Return fallback structure
        return {
            "shadow_parsing": {
                "contour_features": ["undefined shape"],
                "geometric_shape": "abstract form",
                "emotional_association": "mysterious"
            },
            "concept_proposal": {
                "candidates": [
                    {"name": "Mystery Creature", "reason": "Shape is ambiguous"}
                ],
                "selected": 0,
                "selection_reason": "Only option available"
            },
            "image_prompt": {
                "prompt": "A cute mysterious cartoon creature",
                "negative_prompt": "dark, scary, realistic",
                "style": "Studio Ghibli, bright colors"
            },
            "story_outline": {
                "beginning": "A creature appears",
                "development": "It goes on an adventure",
                "climax": "Faces a challenge",
                "resolution": "Finds happiness",
                "moral": "Every shape has a story"
            }
        }
    except Exception as e:
        print(f"Error in analyze_shadow_structured: {e}")
        import traceback
        traceback.print_exc()
        return None

