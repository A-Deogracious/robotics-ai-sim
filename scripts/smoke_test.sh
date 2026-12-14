#!/bin/bash
for r in robot1 robot2 robot3; do
  out=$(docker compose exec -T sim bash -c "source /opt/ros/jazzy/setup.bash && timeout 15 ros2 topic echo /$r/odom --once" 2>&1 | grep -c "position")
  if [ "$out" -ge 1 ]; then echo "PASS $r odom"; else echo "FAIL $r odom"; fi
done
