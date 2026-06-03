#!/usr/bin/env python3

import math

import rclpy

from rclpy.node import Node
from std_msgs.msg import Int64


class WheelOdometry(Node):
    
    def __init__(self):
        
        super().__init__("wheel_odometry")
        
        # Robot Parameters
        self.wheel_radius = 0.04
        self.wheel_separation = 0.30
        self.ticks_per_revolution = 16300
        
        self.meters_per_tick = (
            (2.0 * math.pi * self.wheel_radius) / self.ticks_per_revolution
        )
        
        # Robot pose
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        
        # Ticks tracking
        self.left_ticks = 0
        self.right_ticks = 0
        
        self.prev_left_ticks = 0
        self.prev_right_ticks = 0
        
        # Ticks subscription
        self.left_tick_sub = self.create_subscription(
            Int64,
            "/left_ticks",
            self.left_callback,
            10
        )
        
        self.right_tick_sub = self.create_subscription(
            Int64,
            "/right_ticks",
            self.right_callback,
            10
        )
        
        self.timer = self.create_timer(0.05, self.update_odometry)
        
        self.get_logger().info("Wheel Odometry Started.")
        
    def left_callback(self, msg):
        self.left_ticks = msg.data
        
    def right_callback(self, msg):
        self.right_ticks = msg.data
        
    def update_odometry(self):
        
        delta_left_ticks = (
            self.left_ticks - self.prev_left_ticks
        )
        
        delta_right_ticks = (
            self.right_ticks - self.prev_right_ticks
        )
        
        self.prev_left_ticks = self.left_ticks
        self.prev_right_ticks = self.right_ticks
        
        left_distance = (delta_left_ticks * self.meters_per_tick)
        right_distance = (delta_right_ticks * self.meters_per_tick)
        
        delta_distance = (left_distance + right_distance) / 2.0
        delta_theta = (right_distance - left_distance) / self.wheel_separation
        
        self.theta += delta_theta
        self.theta = math.atan2(
            math.sin(self.theta),
            math.cos(self.theta)
        )
        
        self.x += (
            delta_distance * math.cos(self.theta + delta_theta / 2.0)
        )
        
        self.y += (
            delta_distance * math.sin(self.theta + delta_theta / 2.0)
        )
        
        self.get_logger().info(
            f"x={self.x:.3f}  "
            f"y={self.y:.3f}  "
            f"theta={self.theta:.3f}"
        )


def main(args=None):

    rclpy.init(args=args)

    node = WheelOdometry()

    try:

        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == '__main__':
    main()