import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            # 1. The Official Driver slamtec
            Node(
                package="sllidar_ros2",
                executable="sllidar_node",
                name="sllidar_node",
                parameters=[
                    {
                        "channel_type": "serial",
                        "serial_port": "/dev/ttyUSB0",
                        "serialbaudrate": 460800,
                        "frame_id": "laser",
                        "inverted": False,
                        "angle_compensate": True,
                        "scan_mode": "Standard",
                    }
                ],
                output="screen",
            ),
            # Static TF: base_link -> laser
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="base_link_to_laser",
                arguments=["0", "0", "0.09", "0", "0", "0", "base_link", "laser"],
            ),
        ]
    )
