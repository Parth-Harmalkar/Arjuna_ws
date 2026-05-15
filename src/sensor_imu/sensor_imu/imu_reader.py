#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu


class ImuReader(Node):
    def __init__(self):
        super().__init__("imu_reader")
        self.subscription = self.create_subscription(Imu, "/imu", self.imu_callback, 10)

        self.get_logger().info("IMU Reader Started.")

    def imu_callback(self, msg):
        self.get_logger().info(
            f"Orientation ->"
            f"x : {msg.orientation.x:.3f}, "
            f"x : {msg.orientation.y:.3f}, "
            f"x : {msg.orientation.z:.3f}, "
            f"w : {msg.orientation.w:.3f}"
        )


def main(args=None):
    rclpy.init(args=args)
    node = ImuReader()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
