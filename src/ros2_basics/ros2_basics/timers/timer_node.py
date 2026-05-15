#!/usr/bin/env python3

import rclpy
from rclpy.node import Node


class MultiTimerNode(Node):
    def __init__(self):
        super().__init__("multi_timer_node")

        # Timer 1 : High frequency (2Hz - every 0.5s)
        self.fast_timer = self.create_timer(0.5, self.fast_callback)

        # Timer 2 : Low frequency (0.5Hz - every 2s)
        self.slow_timer = self.create_timer(2, self.slow_callback)

        self.fast_count = 0
        self.slow_count = 0
        self.get_logger().info("Multi Timer Node Started")

    def fast_callback(self):
        self.fast_count += 1
        self.get_logger().info(f"FAST (2Hz) loop execution: {self.fast_count}")

    def slow_callback(self):
        self.slow_count += 1
        # Using a warning just to make it visually distinct in terminal
        self.get_logger().warn(f"SLOW (0.5Hz) loop execution: {self.slow_count}")


def main(args=None):
    rclpy.init(args=args)
    node = MultiTimerNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
