# SALVAGE
<img width="1422" height="725" alt="image" src="https://github.com/user-attachments/assets/5eb0f928-ac74-4dcf-b25f-c86c7274da16" />
<img width="1422" height="725" alt="image" src="https://github.com/user-attachments/assets/59ba0ebb-356a-4b44-be8d-126eb69fd705" />

Version 1.0

SALVAGE is a minimal, high-contrast dashboard designed to repurpose decade-old tablets into functional 3D printer status displays. It was built specifically to rescue devices like the Verizon Ellipsis 7 (Android 5, Chrome 50) from becoming e-waste.

The project uses a Flask-based Python backend to proxy data from the Home Assistant REST API, ensuring compatibility with older browsers that cannot handle modern Home Assistant frontends or heavy JavaScript frameworks.

## Features

- High-contrast, massive typography designed for visibility across a workshop.
- Legacy browser compatibility using ES5-compliant JavaScript (XMLHttpRequest).
- In-memory state caching to handle transient "Unavailable" states from printer integrations.
- Tap-to-fullscreen support for older Android Chrome versions.
- Standalone web app meta tags for "Add to Home Screen" usage.
- Dockerized for easy deployment.

## Prerequisites

- A Home Assistant instance.
- A Long Lived Access Token from Home Assistant.
- Docker installed on your host machine.

## Configuration

The application is configured via environment variables:

- HA_URL: The full URL of your Home Assistant instance (e.g., https://your-ha-instance.com).
- HA_TOKEN: Your Home Assistant Long Lived Access Token.
- ENTITY_IDS: A comma-separated list of sensor entities you wish to track.
- PORT: The container listens on port 5000.

## Deployment

Build the image:
docker build -t salvage .

Run the container:
docker run -d \
  --name=salvage \
  -p 5050:5000 \
  -e HA_URL="YOUR_HA_URL" \
  -e HA_TOKEN="YOUR_HA_TOKEN" \
  -e ENTITY_IDS="sensor.k2_ba12_print_status,sensor.k2_ba12_print_progress,sensor.k2_ba12_nozzle_temperature,sensor.k2_ba12_bed_temperature,sensor.k2_ba12_chamber_temperature,sensor.k2_ba12_print_time_left,sensor.k2_ba12_working_layer,sensor.k2_ba12_real_time_flow" \
  --restart=unless-stopped \
  salvage

## Customization

SALVAGE is designed to be easily modified for different devices or data types. The frontend (templates/index.html) uses vanilla CSS and simple grid layouts that can be adjusted for different screen aspect ratios or older rendering engines.

The backend (app.py) handles the heavy lifting of API communication and state caching, allowing the tablet to remain responsive even with slow hardware.
