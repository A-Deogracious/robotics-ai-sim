#!/bin/bash
source /opt/ros/jazzy/setup.bash
export DISPLAY=:1
export LIBGL_ALWAYS_SOFTWARE=1
Xvfb :1 -screen 0 1280x720x24 &
sleep 2
fluxbox &
x11vnc -display :1 -forever -nopw -shared -rfbport 5900 &
websockify --web=/usr/share/novnc 6080 localhost:5900 &
W=/opt/ros/jazzy/opt/gz_sim_vendor/share/gz/gz-sim8/worlds/diff_drive.sdf
gz sim -s -r $W &
sleep 5
gz sim -g &
ros2 run ros_gz_bridge parameter_bridge \
 '/model/vehicle_blue/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist' \
 '/model/vehicle_blue/odometry@nav_msgs/msg/Odometry[gz.msgs.Odometry' \
 '/model/vehicle_green/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist' \
 '/model/vehicle_green/odometry@nav_msgs/msg/Odometry[gz.msgs.Odometry' \
 --ros-args \
 -r /model/vehicle_blue/cmd_vel:=/robot1/cmd_vel \
 -r /model/vehicle_blue/odometry:=/robot1/odom \
 -r /model/vehicle_green/cmd_vel:=/robot2/cmd_vel \
 -r /model/vehicle_green/odometry:=/robot2/odom
