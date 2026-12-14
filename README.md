# Robotics AI Simulation and Infrastructure

Docker-based ROS 2 Jazzy + Gazebo simulation with AI agents in separate containers.

## Quick start
    cp .env.example .env   # or use the provided .env
    docker compose up -d --build
    ./scripts/smoke_test.sh
Open http://localhost:6080/vnc.html and click Connect to watch the robots.
Stop with: docker compose down

## Services
- sim: Gazebo (diff_drive world), ROS-Gazebo bridge, noVNC view on port 6080
- agent1: circle agent driving robot1
- agent2: square agent driving robot2
- robot3: stand-in physical robot (no Gazebo)
- agent3: circle agent driving robot3

## Interface contract
- ROS_DOMAIN_ID=30, FASTDDS_BUILTIN_TRANSPORTS=UDPv4
- Topics per robot: /<robot>/cmd_vel (Twist), /<robot>/odom (Odometry)

## Connecting a real robot
Make the robot publish /robot3/odom and subscribe to /robot3/cmd_vel on the
same ROS_DOMAIN_ID, then stop the robot3 stand-in container. Agents need no changes.

## Troubleshooting
- apt 403 errors during build: the Dockerfile switches apt to https.
- Slow view: Gazebo uses software rendering.
