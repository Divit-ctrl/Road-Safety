# JunctionGuard

AI-powered candidate near-miss detection and intersection safety review.

This project contains:
- React + Vite dashboard
- Express REST API with MongoDB persistence and JWT authentication
- FastAPI computer-vision worker using OpenCV, Ultralytics YOLO and ByteTrack
- Candidate conflict screening, event review, analytics, heatmap and PDF report export

## Repository layout

```
JunctionGuard/
├── frontend/       # React/Vite dashboard
├── backend/        # Express API and MongoDB models
├── ai-service/     # FastAPI video-analysis worker
└── docs/           # Architecture, API and setup documentation
```

## Setup

See the project setup guide in `docs/setup-guide.md` once the full source tree is added.

### Safety note
Outputs are candidate traffic conflicts for human review, not accident counts, collision probabilities or guaranteed accident predictions. Current trajectory measurements are in image-space pixels; physical speed and distance require camera calibration.

## Prototype limitations
- Uploaded video only; live RTSP ingestion is not configured.
- Conflict screening is a heuristic prototype and requires validation.
- Auto-rickshaw recognition needs a suitable custom model.
- The local worker queue is in-memory and is not production-grade.
- Authentication and deployment security need further hardening before production use.
