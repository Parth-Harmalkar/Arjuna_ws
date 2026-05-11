from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription(
        [
            # Start talker Node
            Node(
                package="ros2_basics",
                executable="talker",
                name="my_talker",
                output="screen",
            ),
            # Start Listener Node
            Node(
                package="ros2_basics",
                executable="listener",
                name="my_listener",
                output="screen",
            ),
            # Start Param Node with custom parameter values
            Node(
                package="ros2_basics",
                executable="param_node",
                name="custom_param_node",
                parameters=[{"my_string": "Launched from Python!"}],
                output="screen",
            ),
        ]
    )
