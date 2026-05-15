#!/usr/bin/env python3

import rclpy
from rclpy.node import Node


class ParamNode(Node):
    def __init__(self):
        super().__init__("param_node")

        # 1. Declare parameter with default value
        # (name, default_value)
        self.declare_parameter("my_string", "Hello World")
        self.declare_parameter("timer_period", 1.0)

        # 2. Get parameters
        my_param = self.get_parameter("my_string").get_parameter_value().string_value
        timer_period = (
            self.get_parameter("timer_period").get_parameter_value().double_value
        )

        self.get_logger().info(
            f"Node started with param: {my_param} and period : {timer_period}"
        )

        # Create a timer using the parameter value
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        # 3. We can also fetch the parameter dynamically inside the loop
        # This allows us to update the behaviour while the node is still running
        current_msg = self.get_parameter("my_string").get_parameter_value().string_value
        self.get_logger().info(f"Current message : {current_msg}")


def main(args=None):
    rclpy.init(args=args)
    node = ParamNode()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()

# ros2 run ros2_basics param_node --ros-args -p my_string:="ROS 2 is awesome"
# ros2 param set /param_node my_string "Updated on the fly!"
