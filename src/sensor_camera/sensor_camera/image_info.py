#!/usr/bin/env python3

import time
import rclpy

from rclpy.node import Node
from sensor_msgs.msg import Image


class ImageInfo(Node):
    def __init__(self):
        super().__init__("image_info_node")

        self.subscription = self.create_subscription(
            Image, "/camera/raw_image", self.image_callback, 10
        )

        self.frame_count = 0
        self.last_time = time.time()

        self.get_logger().info("Image Info Node Started")

    def image_callback(self, msg):

        self.frame_count += 1

        current_time = time.time()
        elasped_time = current_time - self.last_time

        if elasped_time > 1.0:
            fps = self.frame_count / elasped_time

            self.get_logger().info(
                f"\n"
                f"Resolution : {msg.width} x {msg.height}\n"
                f"Encoding : {msg.encoding}\n"
                f"FPS : {fps:.2f}\n"
                f"Step size : {msg.step}"
            )

            self.frame_count = 0
            self.last_time = current_time


def main(args=None):

    rclpy.init(args=args)

    node = ImageInfo()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
