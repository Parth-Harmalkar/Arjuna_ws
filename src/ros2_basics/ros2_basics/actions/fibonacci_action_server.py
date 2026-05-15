#!/usr/bin/env python3

import time
import rclpy
from rclpy.node import Node
from rclpy.action.server import ActionServer
from action_tutorials_interfaces.action import Fibonacci


class FibonacciActionServer(Node):
    def __init__(self):
        super().__init__("fibonacci_action_server")
        self.action_server = ActionServer(
            self, Fibonacci, "fibonacci", self.execute_callback
        )

        self.get_logger().info("Fibonacci Action Server ready.")

    def execute_callback(self, goal_handle):
        self.get_logger().info("Executing goal...")

        # Initialize feedback
        feedback_msg = Fibonacci.Feedback()
        feedback_msg.partial_sequence = [0, 1]

        # Calculate Fibonacci Sequence
        for i in range(1, goal_handle.request.order):
            feedback_msg.partial_sequence.append(
                feedback_msg.partial_sequence[i] + feedback_msg.partial_sequence[i - 1]
            )

            # Publish back to the client
            self.get_logger().info(f"Feedback : {feedback_msg.partial_sequence}")
            goal_handle.publish_feedback(feedback_msg)
            time.sleep(1.0)  # Simulate a long running task

        goal_handle.succeed()

        # Send final result
        result = Fibonacci.Result()
        result.sequence = feedback_msg.partial_sequence
        return result


def main(args=None):
    rclpy.init(args=args)
    node = FibonacciActionServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()


# ros2 action send_goal --feedback /fibonacci action_tutorials_interfaces/action/Fibonacci "{order: 5}"
