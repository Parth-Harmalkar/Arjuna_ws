from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    return LaunchDescription(
        [
            # Ultrasonic Driver
            Node(
                package="sensor_ultrasonic",
                executable="ultrasonic_node",
                name="ultrasonic_nod",
                output="screen",
            ),
            # Left Ultrasonic TF
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="base_link_to_ultra_left",
                arguments=[
                    "0.15",
                    "0.1",
                    "0.05",
                    "0",
                    "0",
                    "0",
                    "base_link",
                    "ultrasonic_front_left",
                ],
            ),
            # Right Ultrasonic TF
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="base_link_to_ultra_right",
                arguments=[
                    "0.15",
                    "-0.1",
                    "0.05",
                    "0",
                    "0",
                    "0",
                    "base_link",
                    "ultrasonic_front_right",
                ],
            ),
        ]
    )
