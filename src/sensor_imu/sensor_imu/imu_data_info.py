#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu


class ImuDataInfo(Node):
    def __init__(self):
        super().__init__("imu_data_info")
        self.subscription = self.create_subscription(Imu, "/imu", self.imu_callback, 10)

        self.get_logger().info("Imu data info Node started.")

    def imu_callback(self, msg):
        self.get_logger().info(
            f"\n"
            f"Angular Velocity:\n"
            f"x : {msg.angular_velocity.x:.3f}\n"
            f"y : {msg.angular_velocity.y:.3f}\n"
            f"z : {msg.angular_velocity.z:.3f}\n"
            f"\n"
            f"Acceleration: \n"
            f"x : {msg.acceleration.x:.3f}\n"
            f"y : {msg.acceleration.y:.3f}\n"
            f"z : {msg.acceleration.z:.3f}\n"
        )


def main(args=None):
    rclpy.init(args=args)
    node = ImuDataInfo()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
