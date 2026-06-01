from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            # Camera Node
            Node(
                package="sensor_camera",
                executable="camera_node",
                name="camera_node",
                output="screen",
            ),
            # Ai Detection Node
            Node(
                package="sensor_camera",
                executable="ai_detection_node",
                name="ai_detection_node",
                output="screen",
            ),
            # Base -> Camera
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="base_link_to_camera",
                arguments=[
                    "0.1",
                    "0",
                    "0.2",
                    "0",
                    "0",
                    "0",
                    "base_link",
                    "camera_link",
                ],
            ),
            # Camera -> Optical
            Node(
                package="tf2_ros",
                executable="static_transform_publisher",
                name="camera_link_to_optical",
                arguments=[
                    "0",
                    "0",
                    "0",
                    "-0.5",
                    "0.5",
                    "-0.5",
                    "0.5",
                    "camera_link",
                    "camera_optical_frame",
                ],
            ),
        ]
    )
