# Pic Generator 🎨

AI 电影探班合影生成器 - 穿越到电影制片现场，与你最爱的角色共同开启幕后时光。

## 🚀 项目概述

Pic Generator 是一个基于 AI 的极简 Web 应用。用户上传个人照片并指定电影，系统将利用 LLM (Gemini) 生成专业的电影片场扩写 Prompt，再通过纳米香蕉 (Nano Banana) API 生成一张极具真实感的“幕后抓拍”合影。

### 核心功能
* **智能扩写**：自动将电影名扩展为包含摄影机、灯光、剧组人员等元素的专业片场描述。
* **真实合成**：模拟 Candid Behind-the-scenes 摄影风格，实现高质量的图像融合。
* **极简交互**：支持扫码上传、拖拽操作，适配移动端。

## 🛠️ 技术架构

* **前端**: HTML5, Vanilla CSS, Javascript (ES6+)
* **后端**: FastAPI (Python 3.11)
* **AI 能力**:
    * **Text-to-Text**: Google Gemini API (用于动态 Prompt 生成)
    * **Image-to-Image**: Google Nano Banana API (用于图像合成)

## 📦 部署指南

### 1. 环境准备
确保你的环境中已安装 Python 3.11+ 和 Git。

### 2. 获取 API Keys
你需要配置以下环境变量（参考 `.env.example`）：
* `GEMINI_API_KEY`: 从 Google AI Studio 获取。
* `NANO_BANANA_API_URL`: 图像生成服务的 API 地址。
* `NANO_BANANA_API_KEY`: 图像生成服务的 API Key。

### 3. 本地运行
```bash
# 克隆仓库
git clone https://github.com/your-username/Pic-Generator.git
cd Pic-Generator

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows 使用 venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 创建 .env 文件并填入你的 API Key
cp .env.example .env

# 启动服务
uvicorn main:app --reload
```
访问 `http://127.0.0.1:8000` 即可预览项目。

### 4. 自动化构建与部署 (GitHub Actions)
项目包含 `.github/workflows/deploy.yml`，当代码推送至 `main` 分支时，会自动触发：
1. **代码检查**：自动运行 Python 语法检测与依赖验证。
2. **容器化构建**：构建 Docker 镜像并推送至 GitHub Container Registry (GHCR)。

你可以将此镜像部署到任何支持 Docker 的平台（如 Railway, Zeabur, 或私有服务器）。

## 🛡️ 安全提示

* **严禁泄露 API Key**：项目已配置 `.gitignore`，请确保不要将 `.env` 文件提交到代码仓库。
* **前端安全**：所有 API 请求均通过后端中转，关键 API Token 仅在服务器环境变量中存储，不会暴露给前端客户端。

## 📄 许可证
MIT License
