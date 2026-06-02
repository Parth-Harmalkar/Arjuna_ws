#!/usr/bin/env python3

import math

import rclpy

from rclpy.node import Node

from std_msgs.msg import Int64
from nav_msgs.msg import Odometry

from geometry_msgs.msg import Quaternion

from tf_transformations import quaternion_from_euler


class OdomPublisher(Node):

    def __init__(self):

        super().__init__('odom_publisher')

        # Robot Parameters
        self.wheel_radius = 0.04
        self.wheel_separation = 0.30
        self.ticks_per_revolution = 16300

        self.meters_per_tick = (
            2.0 *
            math.pi *
            self.wheel_radius
        ) / self.ticks_per_revolution

        # Pose

        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # Ticks

        self.left_ticks = 0
        self.right_ticks = 0

        self.prev_left_ticks = 0
        self.prev_right_ticks = 0

        self.create_subscription(
            Int64,
            '/left_ticks',
            self.left_callback,
            10
        )

        self.create_subscription(
            Int64,
            '/right_ticks',
            self.right_callback,
            10
        )

        self.odom_pub = self.create_publisher(
            Odometry,
            '/odom',
            10
        )

        self.timer = self.create_timer(
            0.05,
            self.update_odometry
        )

        self.get_logger().info(
            "Odom Publisher Started"
        )

    def left_callback(self, msg):

        self.left_ticks = msg.data

    def right_callback(self, msg):

        self.right_ticks = msg.data

    def update_odometry(self):

        delta_left_ticks = (
            self.left_ticks -
            self.prev_left_ticks
        )

        delta_right_ticks = (
            self.right_ticks -
            self.prev_right_ticks
        )

        self.prev_left_ticks = self.left_ticks
        self.prev_right_ticks = self.right_ticks

        left_distance = (
            delta_left_ticks *
            self.meters_per_tick
        )

        right_distance = (
            delta_right_ticks *
            self.meters_per_tick
        )

        delta_distance = (
            left_distance +
            right_distance
        ) / 2.0

        delta_theta = (
            right_distance -
            left_distance
        ) / self.wheel_separation

        self.theta += delta_theta

        self.x += (
            delta_distance *
            math.cos(self.theta)
        )

        self.y += (
            delta_distance *
            math.sin(self.theta)
        )

        odom = Odometry()

        odom.header.stamp = (
            self.get_clock()
            .now()
            .to_msg()
        )

        odom.header.frame_id = 'odom'

        odom.child_frame_id = 'base_link'

        odom.pose.pose.position.x = self.x
        odom.pose.pose.position.y = self.y

        q = quaternion_from_euler(
            0.0,
            0.0,
            self.theta
        )

        odom.pose.pose.orientation = Quaternion(
            x=q[0],
            y=q[1],
            z=q[2],
            w=q[3]
        )

        self.odom_pub.publish(
            odom
        )


def main(args=None):

    rclpy.init(args=args)

    node = OdomPublisher()

    try:

        rclpy.spin(node)

    except KeyboardInterrupt:

        pass

    finally:

        node.destroy_node()

        rclpy.shutdown()


if __name__ == '__main__':
    main()