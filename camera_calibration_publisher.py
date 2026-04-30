import rclpy
from rclpy.node import Node
from sensor_msgs.msg import CameraInfo

class CalibrationPublisher(Node):
    def __init__(self):
        super().__init__('camera_calibration_publisher')
        self.pub = self.create_publisher(CameraInfo, 'camera_info', 10)
        self.timer = self.create_timer(0.1, self.publish_info)

    def publish_info(self):
        msg = CameraInfo()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'narrow_stereo'

        msg.width  = 1280
        msg.height = 720

        # camera_matrix (K)
        msg.k = [1187.33058,    0.0,      633.39356,
                    0.0,     1184.49856,  387.00925,
                    0.0,        0.0,        1.0     ]

        # distortion (plumb_bob)
        msg.distortion_model = 'plumb_bob'
        msg.d = [-0.266194, 0.186860, -0.000369, 0.000160, 0.000000]

        # rectification matrix (R)
        msg.r = [1., 0., 0.,
                 0., 1., 0.,
                 0., 0., 1.]

        # projection matrix (P)
        msg.p = [1105.46533,    0.0,      632.36817, 0.0,
                    0.0,     1154.00208,  387.62257, 0.0,
                    0.0,        0.0,        1.0,     0.0]

        self.pub.publish(msg)

def main():
    rclpy.init()
    node = CalibrationPublisher()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
