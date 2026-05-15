#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class SectorView(Node):
    def __init__(self):
        super().__init__("sector_view")
        self.lidar_sub = self.create_subscription(
            LaserScan, "/scan", self.sector_callback, 10
        )

        self.get_logger().info("Sector View node started.")

    def sector_callback(self, msg):
        # The scan is a large list, We split it into three chunks
        # Note: Depending on the lidar mounting, index 0 may be front or back
        points_per_sector = len(msg.ranges) // 3

        right_chunk = msg.ranges[0:points_per_sector]
        front_chunk = msg.ranges[points_per_sector : 2 * points_per_sector]
        left_chunk = msg.ranges[2 * points_per_sector :]

        # Helper function to get minimum distance in a sector
        def get_min(sector):
            vals = [r for r in sector if r > msg.range_min]
            return min(vals) if vals else float("inf")

        self.get_logger().info(
            f"\n--- SECTORS ---\n"
            f"LEFT:  {get_min(left_chunk):.2f}m\n"
            f"FRONT: {get_min(front_chunk):.2f}m\n"
            f"RIGHT: {get_min(right_chunk):.2f}m"
        )


def main():
    rclpy.init()
    rclpy.spin(SectorView())
    rclpy.shutdown()
