sequenceDiagram
    actor User
    participant Client as Client App
    participant STT as STT Service
    participant Intent as Intent Engine
    participant Backend as Fintech Backend
    participant TTS as TTS Service

    User->>Client: Speak command
    Client->>STT: Upload audio (WAV)
    STT-->>Client: Text + Confidence
    Client->>Intent: Analyze text
    Intent-->>Client: Intent + Entities
    Client->>Backend: Execute request
    Backend-->>Client: Response text
    Client->>TTS: Convert text to speech
    TTS-->>Client: Audio response
    Client-->>User: Play audio
