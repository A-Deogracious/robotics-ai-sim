import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import os

class CircleAgent(Node):
    def __init__(self):
        super().__init__('circle_agent')
        r = os.environ.get('ROBOT', 'robot1')
        self.pub = self.create_publisher(Twist, f'/{r}/cmd_vel', 10)
        self.create_subscription(Odometry, f'/{r}/odom', self.on_odom, 10)
        self.create_timer(0.1, self.tick)
        self.n = 0

    def tick(self):
        m = Twist()
        m.linear.x = 0.5
        m.angular.z = 0.4
        self.pub.publish(m)

    def on_odom(self, msg):
        self.n += 1
        if self.n % 50 == 0:
            p = msg.pose.pose.position
            self.get_logger().info(f'x={p.x:.2f} y={p.y:.2f}')

rclpy.init()
rclpy.spin(CircleAgent())
