#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class ScanReader(Node):
    def __init__(self):
        super().__init__("scan_reader")
        self.subscription = self.create_subscription(
            LaserScan, "/scan", self.listener_callback, 10
        )
        self.get_logger().info("Scan Reader Node started. Waiting for data ...")

    def listener_callback(self, msg):
        # The range data is an array (list) of distances
        # We grab the middle point (usually directly in front of the sensor)
        middle_index = len(msg.ranges) // 2
        dist_front = msg.ranges[middle_index]

        self.get_logger().info(
            f"Front Distance: {dist_front:.2f}m | Total points : {len(msg.ranges)}"
        )


def main(args=None):
    rclpy.init(args=args)

    node = ScanReader()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
