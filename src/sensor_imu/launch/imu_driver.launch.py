import os
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            # BNO055 Driver
            Node(
                package="imu_bno055",
                executable="bno055_i2c_node",
                name="bno055_i2c_node",
                output="screen",
            ),
            # Static TF
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="base_link_to_imu",
                arguments=["0", "0", "0", "0", "0", "0", "base_link", "imu_link"],
            ),
        ]
    )
