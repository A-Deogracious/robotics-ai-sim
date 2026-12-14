import rclpy, math
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry

class StandIn(Node):
    def __init__(self):
        super().__init__('standin_robot')
        self.x = self.y = self.th = 0.0
        self.v = self.w = 0.0
        self.create_subscription(Twist, '/robot3/cmd_vel', self.on_cmd, 10)
        self.pub = self.create_publisher(Odometry, '/robot3/odom', 10)
        self.dt = 0.05
        self.create_timer(self.dt, self.tick)

    def on_cmd(self, m):
        self.v, self.w = m.linear.x, m.angular.z

    def tick(self):
        self.th += self.w * self.dt
        self.x += self.v * math.cos(self.th) * self.dt
        self.y += self.v * math.sin(self.th) * self.dt
        o = Odometry()
        o.header.stamp = self.get_clock().now().to_msg()
        o.header.frame_id = 'robot3/odom'
        o.child_frame_id = 'robot3/base'
        o.pose.pose.position.x = self.x
        o.pose.pose.position.y = self.y
        o.pose.pose.orientation.z = math.sin(self.th / 2)
        o.pose.pose.orientation.w = math.cos(self.th / 2)
        self.pub.publish(o)

rclpy.init()
rclpy.spin(StandIn())
