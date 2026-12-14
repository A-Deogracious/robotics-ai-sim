# Connecting a Physical Robot

The stand-in (robot3) shows the interface a real robot must provide.

## Interface contract
- ROS_DOMAIN_ID=30 and FASTDDS_BUILTIN_TRANSPORTS=UDPv4 on every machine
- Subscribe: /robot3/cmd_vel (geometry_msgs/msg/Twist)
- Publish: /robot3/odom (nav_msgs/msg/Odometry)

## Steps
1. Put the robot and the computer running the agents on the same network.
2. On the robot, source ROS 2 Jazzy and set the two variables above.
3. Start the robot's driver so it provides the two topics above.
4. Stop the stand-in: docker compose stop robot3
5. Verify: ros2 topic echo /robot3/odom --once
6. Agent3 keeps working unchanged and now drives the real robot.

## Safety
Test with low speeds first (linear.x of 0.1) and keep an emergency stop within reach.

## Limits
Docker Desktop on Windows does not forward DDS multicast to other machines.
For a real robot, run the agents on Linux with network_mode: host,
or run them on the robot itself.
