import time
import rclpy
import cv2
import numpy as np

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class ClickControl(Node):

    def __init__(self):
        super().__init__('click_control')

        self.declare_parameter('speed', 0.2)
        self.declare_parameter('image_topic', '/camera/image_raw')
        self.declare_parameter('move_time', 2.0)

        self.speed = self.get_parameter('speed').value
        self.move_time = self.get_parameter('move_time').value
        image_topic = self.get_parameter('image_topic').value

        self.publisher = self.create_publisher(
            Twist, '/cmd_vel', 10)

        self.subscription = self.create_subscription(
            Image, image_topic, self.image_callback,
            qos_profile_sensor_data)

        self.bridge = CvBridge()
        self.image = None
        self.velocity = 0.0
        self.stop_time = 0.0
        self.last_image = 0.0

        cv2.namedWindow('FOSSBot Control', cv2.WINDOW_AUTOSIZE)

        cv2.setMouseCallback(
            'FOSSBot Control', self.mouse_callback)

        self.timer = self.create_timer(0.1, self.update)

        self.get_logger().info('Click control started')

    def image_callback(self, msg):
        self.image = self.bridge.imgmsg_to_cv2(
            msg, desired_encoding='bgr8')
        self.last_image = time.monotonic()

    def mouse_callback(self, event, x, y, flags, param):

        if event == cv2.EVENT_LBUTTONDOWN:

            if self.image is None or time.monotonic() - self.last_image > 2:
                return

            if y < 240:
                self.velocity = self.speed
            elif y > 240:
                self.velocity = -self.speed
            else:
                self.velocity = 0.0

            self.stop_time = time.monotonic() + self.move_time

        elif event == cv2.EVENT_RBUTTONDOWN:
            self.velocity = 0.0

    def update(self):

        now = time.monotonic()

        if now >= self.stop_time or now - self.last_image > 2:
            self.velocity = 0.0

        msg = Twist()
        msg.linear.x = self.velocity
        self.publisher.publish(msg)

        if self.image is None or now - self.last_image > 2:
            frame = np.zeros((480, 640, 3), dtype=np.uint8)
            cv2.putText(frame, 'Waiting for camera',
                        (100, 200),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (255, 255, 255), 2)
        else:
            frame = cv2.resize(self.image, (640, 480))

        cv2.line(frame, (0, 240), (640, 240),
                 (0, 255, 255), 2)

        cv2.putText(frame, 'FORWARD', (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 255, 0), 2)

        cv2.putText(frame, 'BACKWARD', (20, 280),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 0, 255), 2)

        cv2.putText(frame, f'Speed: {self.velocity:.2f} m/s',
                    (20, 450), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 255, 255), 2)

        cv2.imshow('FOSSBot Control', frame)

        if cv2.waitKey(1) & 0xFF == ord(' '):
            self.velocity = 0.0


def main(args=None):
    rclpy.init(args=args)
    node = ClickControl()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.publisher.publish(Twist())

        cv2.destroyAllWindows()
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
