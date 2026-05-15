#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import Range


class UltrasonicReader(Node):
    def __init__(self):
        super().__init__("ultrasonic_reader")

        self.utra_sub_left = self.create_subscription(
            Range, "/ultrasonic/front_left", self.left_range_callback, 10
        )

        self.utra_sub_right = self.create_subscription(
            Range, "/ultrasonic/front_right", self.right_range_callback, 10
        )

    def left_range_callback(self, msg):
        self.get_logger().info(f"Distance Left : {msg.range:.2f} meters")

    def right_range_callback(self, msg):
        self.get_logger().info(f"Distance Right : {msg.range:.2f} meters")


def main(args=None):

    rclpy.init(args=args)

    node = UltrasonicReader()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
