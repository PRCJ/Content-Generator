# Content Generator — AI Video Platform (InVideo Alternative)

> Professional AI-powered video generator with **Magic Editor** — the standout feature of InVideo. Built with strong focus on the Indian market.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Current Status**: Core engine + Magic Editor + Auto Captions working ✅

---

## Current Capabilities (v0.2)

- **AI Orchestrator** — Prompt → Professional script + scene breakdown (real LLM supported)
- **Magic Editor** — Edit videos using natural language ("Make scene 2 more dramatic")
- **Auto Captions** — Professional subtitles generated automatically
- **Video Composer** — High-quality output with MoviePy + FFmpeg
- Full FastAPI backend

**See [REPORT.md](./REPORT.md)** for full competitive analysis + development roadmap.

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

## Quick Start

```bash
# 1. Setup
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. Run the full demo (Magic Editor + Captions)
python examples/generate_video.py "How Indian creators are building million-dollar businesses with AI"

# 3. Start the API server
uvicorn src.web.main:app --reload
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
