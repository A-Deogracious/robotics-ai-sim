# Setup Guide

## Prerequisites
- Windows 11 with WSL2 (Ubuntu 24.04) and Docker Desktop, or a GitHub Codespace
- Git
- At least 8 GB RAM (12 GB recommended); set a WSL cap with memory=6GB in .wslconfig

## Run locally
    git clone https://github.com/A-Deogracious/robotics-ai-sim.git
    cd robotics-ai-sim
    docker compose up -d --build
    sleep 60
    ./scripts/smoke_test.sh
Open http://localhost:6080/vnc.html and click Connect.

## Run in GitHub Codespaces
1. Code > Codespaces > Create codespace on main.
2. Run the same three commands as above.
3. Make port 6080 public:
       gh codespace ports visibility 6080:public -c $CODESPACE_NAME
       echo "https://${CODESPACE_NAME}-6080.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN}/vnc.html"
4. Open the printed address.
5. Stop the codespace when done to save free hours.

## Known issues
- apt "403 Forbidden" during build: the network blocks http; Dockerfile.sim switches apt to https.
- First build can take 10+ minutes on slow networks.
- Gazebo view is slow because of software rendering.
- Stop everything with: docker compose down
