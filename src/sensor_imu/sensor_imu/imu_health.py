#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu


class ImuHealth(Node):
    def __init__(self):
        super().__init__("imu_health")
        self.imu_sub = self.create_subscription(Imu, "/imu", self.imu_callback, 10)

        self.message_count = 0

        self.timer = self.create_timer(1.0, self.health_check)

        self.get_logger().info("Imu Health Node started.")

    def imu_callback(self, msg):
        self.message_count += 1

    def health_check(self):
        self.get_logger().info(
            f"IMU Publishing properly | Message/sec : {self.message_count}"
        )

        self.message_count = 0


def main(args=None):
    rclpy.init(args=args)
    node = ImuHealth()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
