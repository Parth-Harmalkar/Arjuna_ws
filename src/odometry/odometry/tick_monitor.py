#!/usr/bin/env python3

import rclpy

from rclpy.node import Node
from std_msgs.msg import Int64


class TickMonitor(Node):

    def __init__(self):

        super().__init__('tick_monitor')

        self.left_ticks = 0
        self.right_ticks = 0

        self.create_subscription(
            Int64,
            '/left_ticks',
            self.left_callback,
            10
        )

        self.create_subscription(
            Int64,
            '/right_ticks',
            self.right_callback,
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.display_ticks
        )

    def left_callback(self, msg):

        self.left_ticks = msg.data

    def right_callback(self, msg):

        self.right_ticks = msg.data

    def display_ticks(self):

        self.get_logger().info(
            f"Left: {self.left_ticks} | "
            f"Right: {self.right_ticks}"
        )


def main(args=None):

    rclpy.init(args=args)

    node = TickMonitor()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()