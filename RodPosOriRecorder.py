import csv
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Pose2D
import math
import pandas as pd
import matplotlib.pyplot as plt


class RodDataRecorder(Node):
    def __init__(self):
        super().__init__('RodDataRecorder')
        with open('BlueGoalieLinearPos.csv', 'w', newline="") as f:
            csv.writer(f).writerow(['TimeStamp', 'Y_Pos'])
        with open('BlueDefenderLinearPos.csv', 'w', newline="") as f:
            csv.writer(f).writerow(['TimeStamp', 'Y_Pos'])
        with open('BlueStrikerLinearPos.csv', 'w', newline="") as f:
            csv.writer(f).writerow(['TimeStamp', 'Y_Pos'])
        with open('BlueGoalieAngularPos.csv', 'w', newline="") as f:
            csv.writer(f).writerow(['TimeStamp', 'Ang_Pos'])
        with open('BlueDefenderAngularPos.csv', 'w', newline="") as f:
            csv.writer(f).writerow(['TimeStamp', 'Ang_Pos'])
        with open('BlueStrikerAngularPos.csv', 'w', newline="") as f:
            csv.writer(f).writerow(['TimeStamp', 'Ang_Pos'])

        self.start_time = self.get_clock().now()

        self.BlueGoalieSub = self.create_subscription(
            Pose2D, "/Blue_Goalie_Pos", self.Goalie_Callback, 10)
        self.BlueDefenderSub = self.create_subscription(
            Pose2D, "/Blue_Mid_Pos", self.Defender_Callback, 10)
        self.BlueStrikerSub = self.create_subscription(
            Pose2D, "/Blue_Striker_Pos", self.Striker_Callback, 10)

        self.GoalieY = 0.0
        self.DefY = 0.0
        self.StrikerY = 0.0
        self.GoalieT = 0.0
        self.DefT = 0.0
        self.StrikerT = 0.0

        self.timer = self.create_timer(0.02, self.logging_timer_callback)

    def Goalie_Callback(self, msg):
        self.GoalieY = msg.y
        self.GoalieT = math.radians(msg.theta)

    def Defender_Callback(self, msg):
        self.DefY = msg.y
        self.DefT = math.radians(msg.theta)

    def Striker_Callback(self, msg):
        self.StrikerY = msg.y
        self.StrikerT = math.radians(msg.theta)

    def logging_timer_callback(self):
        now = self.get_clock().now()
        rel_time = f"{(now - self.start_time).nanoseconds / 1e9:.4f}"
        with open('BlueGoalieLinearPos.csv', 'a', newline="") as f:
            csv.writer(f).writerow([rel_time, self.GoalieY])
        with open('BlueDefenderLinearPos.csv', 'a', newline="") as f:
            csv.writer(f).writerow([rel_time, self.DefY])
        with open('BlueStrikerLinearPos.csv', 'a', newline="") as f:
            csv.writer(f).writerow([rel_time, self.StrikerY])
        with open('BlueGoalieAngularPos.csv', 'a', newline="") as f:
            csv.writer(f).writerow([rel_time, self.GoalieT])
        with open('BlueDefenderAngularPos.csv', 'a', newline="") as f:
            csv.writer(f).writerow([rel_time, self.DefT])
        with open('BlueStrikerAngularPos.csv', 'a', newline="") as f:
            csv.writer(f).writerow([rel_time, self.StrikerT])


def plot_and_save():
    rods = [
        ('Goalie',   'BlueGoalieLinearPos.csv',   'BlueGoalieAngularPos.csv',   'blue'),
        ('Defender', 'BlueDefenderLinearPos.csv', 'BlueDefenderAngularPos.csv', 'green'),
        ('Striker',  'BlueStrikerLinearPos.csv',  'BlueStrikerAngularPos.csv',  'red'),
    ]

    for name, linear_file, angular_file, color in rods:
        df_lin = pd.read_csv(linear_file)
        df_ang = pd.read_csv(angular_file)

        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
        fig.suptitle(f'Blue {name} Position Over Time', fontsize=14)

        ax1.plot(df_lin['TimeStamp'], df_lin['Y_Pos'], color=color)
        ax1.set_ylabel('Y Position')
        ax1.set_title('Linear Position')
        ax1.grid(True)

        ax2.plot(df_ang['TimeStamp'], df_ang['Ang_Pos'], color=color)
        ax2.set_ylabel('Angular Position (rad)')
        ax2.set_xlabel('Time (s)')
        ax2.set_title('Angular Position')
        ax2.grid(True)

        plt.tight_layout()
        plt.savefig(f'Blue{name}Plot.png', dpi=150)
        plt.close()
        print(f"Saved: Blue{name}Plot.png")


def main(args=None):
    rclpy.init(args=args)
    node = RodDataRecorder()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        print("Generating plots...")
        plot_and_save()

        node.destroy_node()
        rclpy.shutdown()
        

if __name__ == '__main__':
    main()
