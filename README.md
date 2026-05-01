# AFTDTCapstone

PosOri.py - Subscribed used to capture the position of the ball
MAECalcRods.py - Takes two sets of CSV files to calculate the MAE between the two (Used for rod position and orientation)
MAECalculator.py - Takes two sets of CSV files to calculate the MAE between them (Used for ball position)
RodPosOriRecorder.py - Subscriber that records position and orientation of rods
Camera_calibration_publisher.py - applies camera parameters and filters to raw data
vel_cmd_pub.py - publisher that allows us to publish velocity to specific rods
vel_cmd_pub_all_rods.py - publisher we used to publish velocity commands to test difference between the rods on the table and DT.
