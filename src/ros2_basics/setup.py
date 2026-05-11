from setuptools import find_packages, setup
import os
from glob import glob

package_name = "ros2_basics"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        # This line tells ROS to include all files from the launch folder
        (os.path.join("share", package_name, "launch"), glob("launch/*.py")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="pixel",
    maintainer_email="pixel@todo.todo",
    description="TODO: Package description",
    license="TODO: License declaration",
    extras_require={
        "test": [
            "pytest",
        ],
    },
    entry_points={
        "console_scripts": [
            "hello_node = ros2_basics.beginner_nodes.hello_node:main",
            "talker = ros2_basics.publishers.talker_node:main",
            "listener = ros2_basics.subscribers.listener_node:main",
            "add_server = ros2_basics.services.add_two_ints_server:main",
            "add_client = ros2_basics.services.add_two_ints_client:main",
            "param_node = ros2_basics.parameters.param_node:main",
            "timer_node = ros2_basics.timers.timer_node:main",
            "action_server = ros2_basics.actions.fibonacci_action_server:main",
            "static_tf = ros2_basics.tf_examples.static_broadcaster:main",
            "dynamic_tf = ros2_basics.tf_examples.dynamic_broadcaster:main",
        ],
    },
)
