#!/usr/bin/env python3

import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts


class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__("add_two_ints_client")
        self.client = self.create_client(AddTwoInts, "add_two_ints")

        # Wait for the service to be available
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Service not available , waiting ...")

        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b

        return self.client.call_async(self.req)


def main(args=None):
    rclpy.init(args=args)

    # Simple check for command line arguments
    if len(sys.argv) < 3:
        print("Usage : ros2 run ros2_basics add_client X Y")
        return

    client_node = AddTwoIntsClient()
    future = client_node.send_request(int(sys.argv[1]), int(sys.argv[2]))

    # Spin until future (response) is complete
    rclpy.spin_until_future_complete(client_node, future)

    result = future.result()
    client_node.get_logger().info(f"Result : {result.sum}")

    client_node.destroy_node()
    rclpy.shutdown()


# ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 20, b: 30}"
