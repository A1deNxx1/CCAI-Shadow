# Software PRD – Shadow Stories  
**Turning Shadows into AI Images and Stories**

---

## 1. Product Overview

**Product Name:** Shadow Stories  
**Product Type:** Multimodal AI Creative Software System  

**Core Function:**  
Transform a user-uploaded shadow image into:  
1) A stylised AI-generated image  
2) A short imaginative story  

**Target Users:**  
- Children and families  
- Museum / exhibition visitors  
- Researchers and designers  

**Primary Goals:**  
- Make AI’s visual inference process visible  
- Encourage reflection on how AI interprets data  
- Foster AI literacy through creative storytelling  

---

## 2. Problem Statement

Most AI systems operate as black boxes, especially in image understanding and content generation.  
Children and general users often do not understand:

- How AI interprets visual data  
- How inference affects generated outputs  
- Whether AI content is factual or imaginative  

Shadow Stories makes these processes transparent through a creative, story-based interaction.

---

## 3. Scope

### MVP Features

| Feature | Description |
|--------|-------------|
| Image Upload | Upload a shadow image |
| Image Understanding | AI generates a description |
| Image Generation | AI creates a stylised illustration |
| Story Generation | AI writes a short story |
| Result Display | Show original + AI outputs |
| Reasoning Visualisation | Show AI prompts & steps |

---

## 4. User Flow

Upload Shadow Image
↓
AI Image Description
↓
AI Image + Story Generation
↓
Display Results & Reasoning


---

## 5. Functional Requirements

### FR1 – Image Upload  
Users can upload a shadow image via a web or tablet interface.

**Requirements:**  
- Supports JPG / PNG  
- Max file size: 5MB  
- Preview before submission  

---

### FR2 – Image Understanding  

AI generates a semantic description of the shadow.

**Example Output:**  
> "The image shows a shadow that looks like a small creature with long ears."

Used for:  
- Story generation  
- Explaining AI perception  

---

### FR3 – AI Image Generation  

Generate a stylised illustration based on the shadow image.

**Supported Styles:**  
- Fantasy  
- Storybook  
- Cute  
- Mysterious  

**Output:**  
- High-quality illustration  
- Preserves shadow silhouette  

---

### FR4 – AI Story Generation  

Generate a short story based on the image description.

**Requirements:**  
- 100–200 words  
- Child-friendly tone  
- Clear characters and plot  

---

### FR5 – AI Reasoning Visualisation  

Display intermediate AI reasoning steps:

1. Visual features detected  
2. AI description  
3. Image generation prompt  
4. Story generation prompt  

**Purpose:**  
Help users understand how AI moves from data to imagination.

---

### FR6 – Result Display Interface  

The interface shows:

- Original shadow image  
- AI-generated illustration  
- Story text  
- Reasoning explanation  

---

## 6. Non-Functional Requirements

| Aspect | Requirement |
|--------|-------------|
| Response Time | < 30 seconds |
| Explainability | Show AI prompts |
| Content Safety | Filter inappropriate outputs |
| Privacy | No long-term image storage |
| Usability | Child-friendly interface |

---

## 7. Software Architecture
Frontend (Web / iPad UI)
↓
Backend (Python / Node)
↓
Multimodal AI API: Image Understanding; Image Generation; Story Generation



### System Modules

| Module | Function |
|--------|----------|
| UI | Upload & display |
| Controller | Manage workflow |
| AI Service | Call multimodal models |
| Logger | Store reasoning steps |

---

## 8. Data Flow
Shadow Image → Image Description → Image Prompt → AI Image → Story Prompt → AI Story



## 9. Privacy & Ethics

- Images used only for real-time generation  
- No data used for training  
- No personal data stored  
- AI outputs clearly labelled as "AI-generated"  

---

## 10. Success Metrics

| Dimension | Metric |
|-----------|--------|
| Understanding | Users explain AI process |
| Engagement | Time spent interacting |
| Critical Thinking | Users question AI outputs |
| Satisfaction | User feedback |

---

## 11. MVP Feature Checklist

**Required:**  
- Image upload  
- AI image generation  
- AI story generation  
- Reasoning display  

**Optional:**  
- Style selection  
- Story download  
- Multi-language  
- Save history  

---

## 12. Product Positioning

> Shadow Stories is a multimodal AI system that transforms shadow images into stories and illustrations, helping users understand how AI interprets visual data and generates creative content.

