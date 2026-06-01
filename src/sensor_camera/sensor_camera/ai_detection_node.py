#!/usr/bin/env python3

import os
import cv2
import depthai as dai
import rclpy

from rclpy.node import Node

from sensor_msgs.msg import Image
from cv_bridge import CvBridge

from ament_index_python.packages import get_package_share_directory


class AIDetectionNode(Node):
    def __init__(self):

        super().__init__("ai_detection_node")

        self.bridge = CvBridge()

        self.pub_debug = self.create_publisher(Image, "/camera/image_debug", 10)

        self.labels = [
            "background",
            "aeroplane",
            "bicycle",
            "bird",
            "boat",
            "bottle",
            "bus",
            "car",
            "cat",
            "chair",
            "cow",
            "diningtable",
            "dog",
            "horse",
            "motorbike",
            "person",
            "pottedplant",
            "sheep",
            "sofa",
            "train",
            "tvmonitor",
        ]

        # Pipeline
        self.pipeline = dai.Pipeline()

        # Camera
        cam_rgb = self.pipeline.create(dai.node.ColorCamera)

        cam_rgb.setPreviewSize(640, 360)
        cam_rgb.setInterleaved(False)
        cam_rgb.setFps(30)

        # Neural Network
        detection_nn = self.pipeline.create(dai.node.MobileNetDetectionNetwork)

        package_path = get_package_share_directory("sensor_camera")

        model_path = os.path.join(package_path, "models", "mobilenet-ssd.blob")

        detection_nn.setBlobPath(model_path)

        detection_nn.setConfidenceThreshold(0.5)

        cam_rgb.preview.link(detection_nn.input)

        # RGB Output
        xout_rgb = self.pipeline.create(dai.node.XLinkOut)

        xout_rgb.setStreamName("rgb")

        cam_rgb.preview.link(xout_rgb.input)

        # Detection Output
        xout_nn = self.pipeline.create(dai.node.XLinkOut)

        xout_nn.setStreamName("detections")

        detection_nn.out.link(xout_nn.input)

        # Start Device
        self.device = dai.Device(self.pipeline)

        self.rgb_queue = self.device.getOutputQueue(
            name="rgb", maxSize=4, blocking=False
        )

        self.det_queue = self.device.getOutputQueue(
            name="detections", maxSize=4, blocking=False
        )

        self.timer = self.create_timer(0.03, self.process_frame)

        self.get_logger().info("AI Detection Node Started")

    def process_frame(self):

        in_rgb = self.rgb_queue.tryGet()
        in_det = self.det_queue.tryGet()

        if in_rgb is None:
            return

        frame = in_rgb.getCvFrame()

        if in_det is not None:
            detections = in_det.detections

            h, w = frame.shape[:2]

            for det in detections:
                x1 = int(det.xmin * w)
                y1 = int(det.ymin * h)

                x2 = int(det.xmax * w)
                y2 = int(det.ymax * h)

                label = self.labels[det.label]

                confidence = det.confidence

                # Bounding Box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

                # Label
                text = f"{label} {confidence:.2f}"

                cv2.putText(
                    frame,
                    text,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5,
                    (0, 255, 0),
                    2,
                )

        # Publish Debug Image
        msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")

        msg.header.stamp = self.get_clock().now().to_msg()

        msg.header.frame_id = "camera_optical_frame"

        self.pub_debug.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = AIDetectionNode()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.device.close()

        node.destroy_node()

        rclpy.shutdown()


if __name__ == "__main__":
    main()
