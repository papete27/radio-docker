# Radio Docker

A lightweight, modular radio streaming setup built with Docker.  
This project uses **two containers**:

- **Icecast** – the streaming server
- **Streamer** – a Python + FFmpeg based audio pipeline that generates a playlist and streams MP3 files continuously

The goal is to provide a clean, minimal and reproducible architecture for running a personal radio station without heavy frameworks or complex UIs.

## Features

- Two-container architecture (Icecast + Streamer)
- Continuous MP3 streaming using FFmpeg
- Automatic playlist generation from a bind-mounted directory
- Fully reproducible with Docker Compose
- No external dependencies beyond Docker
- Works with VLC, browsers, Asterisk, and any Icecast-compatible client

## Project Structure

radio-docker/
docker-compose.yml
icecast/
icecast.xml
streamer/
Dockerfile
transmitter.py
source/        # Put your MP3 files here (not included in Git)

## Requirements

- Docker Desktop or Docker Engine
- Docker Compose v2

## Usage

### 1. Clone the repository

git clone https://github.com/papete27/radio-docker
cd radio-docker


### 2. Add your MP3 files

Place them inside:
streamer/source/

### 3. Configure passwords

The Icecast passwords are defined in:
icecast/icecast.xml

<source-password>streamer123</source-password>
<admin-password>admin123</admin-password>

The streamer must use the same source password, configured in docker-compose.yml:

streamer:
  environment:
    ICECAST_SOURCE_PASSWORD: streamer123


### 4. Build the streamer image

docker compose build


### 5. Start the radio

docker compose up -d

### 6. Listen to the stream

Open:
http://localhost:8001/radio


Works in:

- VLC
- Any web browser
- Asterisk (as MOH)
- Any Icecast-compatible client

## Logs

Streamer logs:
docker logs streamer


Icecast logs:

docker logs icecast


## Stopping the radio

docker compose down


## Notes

- The `streamer/source/` directory is intentionally empty in Git and ignored via `.gitignore`.
- The streamer container rebuilds only when you modify the Dockerfile or the Python script.
- Icecast is pulled from Docker Hub and can be updated independently.

## License

MIT License (or whatever you prefer)

## Credits

This project uses the following open‑source components:

- **Icecast** – GPLv2 licensed streaming server  
  https://icecast.org/

- **FFmpeg** – LGPL licensed multimedia framework  
  https://ffmpeg.org/

Special thanks to the open‑source community for providing the tools that make this project possible.

