#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class ScanInfo(Node):
    def __init__(self):
        super().__init__("scan_info")
        self.lidar_sub = self.create_subscription(
            LaserScan, "/scan", self.info_callback, 10
        )
        self.get_logger().info("Scan info Node started. Waiting for data ...")

    def info_callback(self, msg):
        self.get_logger().info(
            "\n"
            + "=" * 30
            + f"\nFRAME: {msg.header.frame_id}"
            + f"\nPOINTS: {len(msg.ranges)}"
            + f"\nMIN/MAX RANGE: {msg.range_min} to {msg.range_max}"
            + f"\nANGLE INCREMENT: {msg.angle_increment:.4f} rad"
            + "\n"
            + "=" * 30
        )

        self.destroy_node()  # Run once and stop
        rclpy.shutdown()


def main(args=None):
    rclpy.init(args=args)
    node = ScanInfo()
    rclpy.spin(node)
