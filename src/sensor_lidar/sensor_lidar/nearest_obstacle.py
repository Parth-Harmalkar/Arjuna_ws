#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math


class NearestObstacle(Node):
    def __init__(self):
        super().__init__("nearest_obstacle")
        self.lidar_sub = self.create_subscription(
            LaserScan, "/scan", self.lidar_callback, 10
        )

        self.get_logger().info("Nearest Obstacle Node started.")

    def lidar_callback(self, msg):
        # Remove 0.0 (too close) and inf(too far)
        valid_points = [r for r in msg.ranges if msg.range_min < r < msg.range_max]

        if valid_points:
            min_val = min(valid_points)
            idx = msg.ranges.index(min_val)

            # Calculate anglge based on index
            angle = math.degrees(msg.angle_min + (idx * msg.angle_increment))
            self.get_logger().info(
                f"Closest: {min_val:.2f}m at an angle {angle:.1f} degrees"
            )


def main(args=None):
    rclpy.init(args=args)
    node = NearestObstacle()

    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
