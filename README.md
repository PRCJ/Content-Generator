# Content Generator — AI Video & Content Platform (InVideo Alternative)

> Research-backed AI-powered platform to generate professional videos, shorts, ads, and social content from text — built for the Indian market and global creators.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Project Overview

This project aims to build a full-featured AI content generator similar to **InVideo**, with strong focus on:
- Indian languages and creator economy
- Fast text-to-video generation
- Powerful natural language editing ("Magic Box")
- Cost-effective architecture

**See [REPORT.md](./REPORT.md)** for complete competitive analysis of all platforms (global + Indian) and detailed development guide.

---

## Key Features (Roadmap)

### MVP (Current Focus)
- [ ] Text / Script / Blog URL → Professional Video
- [ ] AI Script Generation with scene breakdown
- [ ] High-quality multilingual TTS + auto subtitles
- [ ] Stock footage + AI-generated visuals
- [ ] FFmpeg-based video composition
- [ ] Web UI + Export

### Advanced (Phase 2+)
- Natural language video editing ("Change the voice to female Indian accent")
- Consistent character generation
- Platform-specific optimization (YouTube, Reels, Shorts, LinkedIn)
- Brand kits & templates
- API access

---

## Competitive Analysis Summary

### Global Leaders
- InVideo (India) | HeyGen | Synthesia | Creatify | Runway | Kling | Pika

### Top Indian Competitors
| Platform     | Strength                        | Our Opportunity                     |
|--------------|----------------------------------|-------------------------------------|
| Fliki.ai    | Best TTS & voices               | Better editing + generative video  |
| Gan.AI      | Avatars & personalization       | Stronger storytelling & stock      |
| Unscript.ai | Cinematic quality               | Faster & cheaper for SMBs          |
| Predis.ai   | Social media automation         | Full video control + Magic Editor  |

**Full details in [REPORT.md](./REPORT.md)**

---

## Architecture (Recommended)

See detailed architecture diagram and tech stack in the Research Report.

**High-level:**
- Orchestration: LangGraph + Claude 4 / Llama 405B
- TTS: ElevenLabs + Sarvam AI (Indic)
- Visuals: Flux + Wan 2.x / Kling API + Stock RAG
- Composition: FFmpeg + MoviePy
- Frontend: Next.js 15
- Backend: FastAPI

---

## Getting Started (Development)

### Prerequisites
- Python 3.11+
- Node.js 20+
- FFmpeg installed
- API keys for OpenAI/Anthropic, ElevenLabs (or open alternatives)

### Quick Setup

```bash
# Backend (Python)
cd src
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd web
npm install
npm run dev
```

### Run Example (CLI)

```bash
python examples/generate_video.py "Create a 30 second YouTube Short about the benefits of AI for Indian small businesses"
```

---

## Project Structure

```
Content-Generator/
├── REPORT.md                 # Full research + dev guide
├── README.md
├── first commit.py           # Placeholder
├── docs/
├── src/
│   ├── core/                 # Orchestration, timeline models
│   ├── ai/                   # LLM, TTS, Image/Video clients
│   ├── video/                # Composition, subtitles, effects
│   └── web/                  # FastAPI backend
├── web/                      # Next.js frontend (to be added)
├── examples/
├── tests/
└── requirements.txt
```

---

## Development Roadmap

See detailed phases in [REPORT.md](./REPORT.md#5-development-roadmap)

**Phase 1 Goal:** Working end-to-end text-to-video in < 5 minutes.

---

## Contributing

We welcome contributions! Focus areas:
- Indic language TTS & LLM fine-tuning
- Better video composition effects
- New templates for Indian verticals (education, festivals, real estate, coaching)

---

## License

MIT License

---

**Built with research from InVideo, Fliki, Gan.AI, HeyGen, Synthesia, and the broader AI video ecosystem (2026).**

For technical deep-dive, competitive matrix, and exact implementation steps — read the full **[REPORT.md](./REPORT.md)**.
