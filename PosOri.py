#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
import csv
import os
from datetime import datetime

class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__('simple_subscriber')

        # File I/O setup
        self.log_dir = os.path.join(os.getcwd(), 'logs')
        os.makedirs(self.log_dir, exist_ok=True)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

        self.csv_file_x = os.path.join(self.log_dir, f'ball_position_log_x_{timestamp}.csv')
        self.csv_file_y = os.path.join(self.log_dir, f'ball_position_log_y_{timestamp}.csv')

        # Internal state buffers
        self.ball_x = 0.0
        self.ball_y = 0.0

        # Write CSV headers
        with open(self.csv_file_x, 'w', newline='') as f:
            csv.writer(f).writerow(['timestamp', 'pos_x'])

        with open(self.csv_file_y, 'w', newline='') as f:
            csv.writer(f).writerow(['timestamp', 'pos_y'])

        # Track start time for relative timestamps
        self.start_time = self.get_clock().now()

        # Subscription
        self.subscription = self.create_subscription(
            Point,
            'Ball_Position',
            self.ball_callback,
            10
        )

        # Timer-based logger at 50Hz (0.02s) to match first ROS2 node
        self.timer = self.create_timer(0.02, self.logging_timer_callback)

        self.get_logger().info(
            f'Logging at 50Hz.\n'
            f'  X log: {self.csv_file_x}\n'
            f'  Y log: {self.csv_file_y}'
        )

    def ball_callback(self, msg):
        """Buffer the latest x and y positions from the topic."""
        self.ball_x = msg.x
        self.ball_y = msg.y

    def logging_timer_callback(self):
        """Writes buffered x and y to separate CSV files at 50Hz."""
        now = self.get_clock().now()
        rel_time = f"{(now - self.start_time).nanoseconds / 1e9:.4f}"

        with open(self.csv_file_x, 'a', newline='') as f:
            csv.writer(f).writerow([rel_time, self.ball_x])

        with open(self.csv_file_y, 'a', newline='') as f:
            csv.writer(f).writerow([rel_time, self.ball_y])

def main(args=None):
    rclpy.init(args=args)
    node = SimpleSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
