import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO


class YoloSubscriber(Node):

    def __init__(self):
        super().__init__('yolo_subscriber')

        self.bridge = CvBridge()
        self.model = YOLO('/home/christopher/best.pt')

        self.subscription = self.create_subscription(
            Image,
            'camera/image',
            self.image_callback,
            10
        )

        self.get_logger().info('YOLO subscriber started')

    def image_callback(self, message):
        frame = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8')

        results = self.model.predict(
            frame,
            imgsz=320,
            device='cpu',
            verbose=False
        )

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])
                name = self.model.names[class_id]

                self.get_logger().info(
                    f'Detected {name} ({confidence:.2f})'
                )


def main(args=None):
    rclpy.init(args=args)

    node = YoloSubscriber()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
