# Architecture

```mermaid
flowchart LR
  U[Analyst] --> FE[React + Vite]
  FE --> API[Express REST + JWT]
  API --> DB[(MongoDB)]
  API --> AI[FastAPI job service]
  AI --> CV[OpenCV + YOLO + ByteTrack]
  CV --> TA[Trajectory and heuristic conflict screening]
  TA --> AI
  AI --> API
  API --> FE
```

Large video files remain on local disk; MongoDB stores metadata and structured observations. The AI service owns inference and annotated-video generation. Express persists results and serves authenticated dashboard APIs.
