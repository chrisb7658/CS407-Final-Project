import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class CameraPublisher(Node):

    def __init__(self):
        super().__init__('camera_publisher')

        self.publisher = self.create_publisher(Image, 'camera/image', 10)
        self.bridge = CvBridge()
        self.camera = cv2.VideoCapture(0)

        self.timer = self.create_timer(0.1, self.publish_image)

    def publish_image(self):
        ret, frame = self.camera.read()

        if ret:
            message = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
            self.publisher.publish(message)
            self.get_logger().info('Publishing camera image')


def main(args=None):
    rclpy.init(args=args)

    node = CameraPublisher()

    rclpy.spin(node)

    node.camera.release()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
