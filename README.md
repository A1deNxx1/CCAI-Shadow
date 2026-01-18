# Shadow Stories | 影中奇缘 🎨📖

[English](#english) | [简体中文](#chinese)

---

<a name="english"></a>
## English

### 🌟 Project Overview
**Shadow Stories** is a multimodal AI creative system that transforms simple shadow images into vibrant illustrations and enchanting stories. By making the AI's visual inference process transparent, it encourages users to explore how AI interprets data and fosters creativity through technology.

### ✨ Key Features
- **Camera Capture or Upload**: Capture shadows directly from your camera or upload images
- **Real-time AI Reasoning**: Watch the AI think step-by-step with streaming SSE output
- **Image Intelligence**: Analyzes shadow silhouettes using GPT-4 Vision
- **Creative Transformation**: Generates kid-friendly illustrations (Ghibli/Doraemon style)
- **Magical Storytelling**: Crafts short fairy tales inspired by the interpreted character
- **Transparent Reasoning Pipeline**: 5-stage visualization showing AI's interpretation process

### 🧠 AI Reasoning Stages
1. **Shadow Parsing** - Identifies shape, features, and emotional associations
2. **Concept Proposal** - Generates creative character concepts from the silhouette
3. **Image Prompt** - Creates detailed prompts for illustration generation
4. **Story Outline** - Plans story structure with beginning, development, climax, resolution
5. **Final Output** - Complete story + AI-generated illustration

### 🛠 Technology Stack
- **Frontend**: Vite + Vanilla JS + CSS (Responsive Design)
- **Backend**: FastAPI (Python) with SSE Streaming
- **AI Models**: 
  - Vision: GPT-4o
  - Image Generation: DALL-E 3
  - Text Generation: GPT-4o
- **APIs**: OpenAI API

### 🚀 Getting Started

#### Prerequisites
- Python 3.8+
- Node.js & npm
- OpenAI API Key

#### Installation
1. **Clone the repository**
   ```bash
   git clone https://github.com/Mr-Sushi/shadow-stories.git
   cd shadow-stories
   ```

2. **Backend Setup**
   ```bash
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Open Browser**
   Navigate to `http://localhost:5173`

---

<a name="chinese"></a>
## 简体中文

### 🌟 项目概述
**影中奇缘 (Shadow Stories)** 是一个多模态 AI 创意系统。它可以将用户拍摄的简单影子图像转化为充满活力的插画和迷人的童话故事。通过展示 AI 的视觉推理过程，本项目旨在引导用户探索 AI 如何解释数据，并通过科技激发创意。

### ✨ 核心功能
- **摄像头拍摄或上传**：直接用摄像头捕捉影子或上传图片
- **实时AI推理**：通过SSE流式输出观看AI逐步思考过程
- **图像智能解析**：使用 GPT-4 Vision 分析影子轮廓
- **创意图像转化**：生成儿童友好的插画（吉卜力/哆啦A梦风格）
- **梦幻故事创作**：基于解析出的角色编写短篇童话故事
- **推理透明化流水线**：5阶段可视化展示AI解析过程

### 🧠 AI 推理阶段
1. **Shadow Parsing（影子解析）** - 识别形状、特征和情感联想
2. **Concept Proposal（概念提案）** - 从轮廓生成创意角色概念
3. **Image Prompt（图片提示）** - 创建详细的插图生成提示词
4. **Story Outline（故事大纲）** - 规划故事结构：开篇、发展、高潮、结局
5. **Final Output（最终输出）** - 完整故事 + AI生成插图

### 🛠 技术栈
- **前端**: Vite + Vanilla JS + CSS (响应式设计)
- **后端**: FastAPI (Python) + SSE流式传输
- **人工智能模型**: 
  - 视觉: GPT-4o
  - 图像生成: DALL-E 3
  - 文本生成: GPT-4o
- **API**: OpenAI API

### 🚀 快速入门

#### 环境要求
- Python 3.8+
- Node.js & npm
- OpenAI API Key

#### 安装步骤
1. **克隆仓库**
   ```bash
   git clone https://github.com/Mr-Sushi/shadow-stories.git
   cd shadow-stories
   ```

2. **后端设置**
   ```bash
   pip install -r requirements.txt
   cp .env.example .env
   # 编辑 .env 文件并添加您的 OPENAI_API_KEY
   uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
   ```

3. **前端设置**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **打开浏览器**
   访问 `http://localhost:5173`

---

##  Screenshots

### AI Reasoning Process
The transparent 5-stage reasoning pipeline shows how AI interprets your shadow:
- Compact one-line display for each stage
- Real-time streaming updates
- English output for creative interpretation

### Final Output
- Original shadow image
- AI-generated cartoon illustration
- Complete fairy tale story

---

## 🙏 Acknowledgements
Inspired by Xixiang's children's imagination and the power of multimodality.
