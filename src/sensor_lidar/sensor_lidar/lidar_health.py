import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class LidarHealth(Node):
    def __init__(self):
        super().__init__("lidar_health")
        self.sub = self.create_subscription(LaserScan, "/scan", self.callback, 10)

    def callback(self, msg):
        # Count how many 'inf' or '0.0' points we have
        total_points = len(msg.ranges)
        invalid_points = sum(
            1 for r in msg.ranges if r <= msg.range_min or r >= msg.range_max
        )

        health_percent = ((total_points - invalid_points) / total_points) * 100

        if health_percent < 50:
            self.get_logger().warn(
                f"POOR HEALTH: Only {health_percent:.1f}% of points are valid!"
            )
        else:
            self.get_logger().info(f"Health OK: {health_percent:.1f}% valid data.")


def main():
    rclpy.init()
    rclpy.spin(LidarHealth())
    rclpy.shutdown()
