import rclpy
from rclpy.node import Node
from custom_msgs.msg import VelCmdMsg

class Vel_Cmd_pub(Node):
	
	def __init__(self):
		super().__init__('velocity_publisher')
		self.publisher_ = self.create_publisher(VelCmdMsg, 'Vel_Cmd_topic', 10)
		self.get_logger().info("Velocity publisher started. Enter velocity command: ")
	
	def publish_vel_cmd(self, LJ, RJ, LV, RV):
		
		msg = VelCmdMsg()
		msg.linearjoint = LJ
		msg.revolutejoint = RJ
		msg.linearcmd = LV
		msg.revolutecmd = -RV
		
		self.publisher_.publish(msg)
		self.get_logger().info(f"published")
		
def main(args=None):
	
	rclpy.init(args=args)
	node = Vel_Cmd_pub()
	
	try:
	
		while rclpy.ok():
		
			RodName = input("Please enter the name of the rod you want to move: ")
			if RodName == "BlueStriker":
				linJoint = "Slider_38"
				revJoint = "Revolute_39"
				
			elif RodName == "RedDefender":
				linJoint = "Slider_45"
				revJoint = "Revolute_46"
				
			elif RodName == "RedGoalie":
				linJoint = "Slider_53"
				revJoint = "Revolute_54"
				
			elif RodName == "BlueDefender":
				linJoint = "Slider_55"
				revJoint = "Revolute_56"
				
			elif RodName == "RedStriker":
				linJoint = "Slider_62"
				revJoint = "Revolute_63"
				
			elif RodName == "BlueGoalie":
				linJoint = "Slider_69"
				revJoint = "Revolute_70"
				
			else:
				continue
				
			LinearInput = input("Please enter linear velocity command: ")
			RevoluteInput = input("Please enter revolute velocity command: ")
			
			
			
			
			
			try:
			
				LinearInput = float(LinearInput)
				RevoluteInput = float(RevoluteInput)
			except ValueError:
				node.get_logger().warn("Invalid value")
				continue
				
			node.publish_vel_cmd(linJoint, revJoint, LinearInput, RevoluteInput)
			
	except KeyboardInterrupt:
		pass
	finally:
		node.destroy_node()
		rclpy.shutdown()
		
if __name__ == '__main__':
	main()
	
