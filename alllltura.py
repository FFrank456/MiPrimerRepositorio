#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Range  # /drone/sonar publica Range

class AlturaNode(Node):
    def __init__(self):
        super().__init__('altura_node')
        self.altura = float('nan')
        self.create_subscription(Range, '/drone/sonar', self._cb, 10)
        self.create_timer(0.1, self._tick)  # 10 Hz

    def _cb(self, msg: Range):
        self.altura = msg.range  # metros

    def _tick(self):
        if self.altura == self.altura:  # not NaN
            self.get_logger().info(f'Altura: {self.altura:.2f} m')
        else:
            self.get_logger().info('Altura: (sin datos)')

def main():
    rclpy.init()
    node = AlturaNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
