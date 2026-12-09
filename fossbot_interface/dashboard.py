import time
import rclpy
import cv2
import numpy as np

from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from nav_msgs.msg import Odometry


class Dashboard(Node):

    def __init__(self):
        super().__init__('dashboard')

        self.declare_parameter('odom_topic', '/odom')

        odom_topic = self.get_parameter('odom_topic').value

        self.subscription = self.create_subscription(
            Odometry,
            odom_topic,
            self.odom_callback,
            qos_profile_sensor_data)

        self.velocity = 0.0
        self.position = 0.0
        self.last_odom = None

        self.timer = self.create_timer(0.1, self.update)

        self.get_logger().info('Dashboard started')

    def odom_callback(self, msg):

        self.velocity = msg.twist.twist.linear.x
        self.position = msg.pose.pose.position.x
        self.last_odom = time.monotonic()

    def update(self):

        frame = np.zeros((300, 640, 3), dtype=np.uint8)
        frame[:] = (30, 30, 30)

        font = cv2.FONT_HERSHEY_SIMPLEX

        cv2.putText(frame, 'FOSSBot Dashboard',
                    (20, 40), font, 1, (255, 255, 255), 2)

        active = (
            self.last_odom is not None
            and time.monotonic() - self.last_odom < 2.0
        )

        if active:
            velocity = f'Velocity: {self.velocity:.3f} m/s'
            position = f'Position X: {self.position:.3f} m'
            status = 'Odometry active'
        else:
            velocity = 'Waiting for odometry...'
            position = ''
            status = 'No data'

        cv2.putText(frame, velocity,
                    (20, 120), font, 0.9, (0, 255, 0), 2)

        cv2.putText(frame, position,
                    (20, 200), font, 0.9, (255, 200, 0), 2)

        cv2.putText(frame, status,
                    (20, 280), font, 0.6, (200, 200, 200), 1)

        cv2.imshow('Dashboard', frame)
        cv2.waitKey(1)


def main(args=None):

    rclpy.init(args=args)
    node = Dashboard()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        cv2.destroyAllWindows()
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
