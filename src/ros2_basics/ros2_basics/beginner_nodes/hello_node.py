#!/usr/bin/env python3

import rclpy
from rclpy.node import Node


class HelloNode(Node):
    def __init__(self):
        # Initialize the node with the name "hello_node"
        super().__init__("hello_node")

        # Create a timer that calls the callback every 1.0 second
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info("Hello Node has been started")

        self.i = 0

    def timer_callback(self):
        # Log a message to the console
        self.get_logger().info(f"Hello from Newrro : {self.i}")
        self.i += 1


def main(args=None):
    rclpy.init(args=args)
    node = HelloNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
