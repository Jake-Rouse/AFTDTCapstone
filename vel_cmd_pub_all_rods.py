import rclpy
from rclpy.node import Node
from custom_msgs.msg import VelCmdMsg
import math


class Vel_Cmd_pub_all_rods(Node):

    def __init__(self):
        super().__init__('velocity_publisher_all_rods')

        self.publisher_ = self.create_publisher(VelCmdMsg, 'Vel_Cmd_topic', 10)
        self.get_logger().info("Velocity publisher started.")

        # Timer for the control loop at 10Hz (0.1 seconds)
        self.timer = self.create_timer(0.1, self.control_loop)
        
        self.direction = 1

        # Counter for generating time-varying signals
        self.count = 0.0

        self.get_logger().info('AFT Gen3 Velocity Test Client Started')

    def control_loop(self):

        RevoluteInput = self.direction * (2.0 * math.pi / 5.0)
        LinearInput   = self.direction * (0.143 / 10)

        linJoint = "Slider_69"
        revJoint = "Revolute_70"
        self.publish_vel_cmd(linJoint, revJoint, LinearInput, RevoluteInput)

        linJoint = "Slider_55"
        revJoint = "Revolute_56"
        self.publish_vel_cmd(linJoint, revJoint, LinearInput, RevoluteInput)

        linJoint = "Slider_38"
        revJoint = "Revolute_39"
        self.publish_vel_cmd(linJoint, revJoint, LinearInput, RevoluteInput)

        self.count += 0.1
        
        if self.count >= 2.0:
            self.count = 0.0
            self.direction *= -1
            self.get_logger().info(f'Direction flipped → {"positive" if self.direction == 1 else "negative"}')

    def publish_vel_cmd(self, LJ, RJ, LV, RV):

        msg = VelCmdMsg()
        msg.linearjoint = LJ
        msg.revolutejoint = RJ
        msg.linearcmd = LV
        msg.revolutecmd = -RV

        self.publisher_.publish(msg)
        self.get_logger().info("published")


def main(args=None):

    rclpy.init(args=args)
    node = Vel_Cmd_pub_all_rods()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
