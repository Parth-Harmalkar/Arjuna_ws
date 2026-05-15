#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu


class RotationTracker(Node):
    def __init__(self):
        super().__init__("rotation_tracker")
        self.subscription = self.create_subscription(Imu, "/imu", self.imu_callback, 10)

        self.get_logger().info("Imu Rotation Tracker Node started.")

    def imu_callback(self, msg):
        z_rotation_speed = msg.angular_velocity.z

        self.get_logger().info(f"Yaw Rotation speed : {z_rotation_speed:.3f} rad/s")


def main(args=None):
    rclpy.init(args=args)
    node = RotationTracker()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
