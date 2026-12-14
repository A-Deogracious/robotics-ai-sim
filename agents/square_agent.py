import rclpy, os
from rclpy.node import Node
from geometry_msgs.msg import Twist

class SquareAgent(Node):
    def __init__(self):
        super().__init__('square_agent')
        r = os.environ.get('ROBOT', 'robot2')
        self.pub = self.create_publisher(Twist, f'/{r}/cmd_vel', 10)
        self.create_timer(0.1, self.tick)
        self.t = 0

    def tick(self):
        m = Twist()
        phase = (self.t // 30) % 2
        if phase == 0:
            m.linear.x = 0.5
        else:
            m.angular.z = 0.5
        self.pub.publish(m)
        self.t += 1
        if self.t % 30 == 0:
            self.get_logger().info('driving' if phase == 1 else 'turning')

rclpy.init()
rclpy.spin(SquareAgent())
