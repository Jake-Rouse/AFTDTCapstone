#!/usr/bin/env python3
import csv
import os
import matplotlib.pyplot as plt

# ============================================================
# SET YOUR FILE PATHS HERE
# ============================================================
BALL_DATA_LOGGER_X = '/home/jacobrouse/ros2_ws/src/aft_gen3_logger/aft_gen3_logger/logs/ball_tracking_log_x_20260427_143458.csv'   # From BallDataLogger
SUBSCRIBER_X       = '/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/logs/ball_position_log_x_20260427_143457.csv'   # From SimpleSubscriber

BALL_DATA_LOGGER_Y = '/home/jacobrouse/ros2_ws/src/aft_gen3_logger/aft_gen3_logger/logs/ball_tracking_log_y_20260427_143458.csv'   # From BallDataLogger
SUBSCRIBER_Y       = '/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/logs/ball_position_log_y_20260427_143457.csv'   # From SimpleSubscriber
# ============================================================


def read_csv_columns(filepath: str) -> tuple:
    """Reads timestamp (col 0) and value (col 1) from a CSV file, skipping the header."""
    timestamps = []
    values = []
    with open(filepath, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            try:
                timestamps.append(float(row[0]))
                values.append(float(row[1]))
            except (ValueError, IndexError):
                pass  # Skip any malformed rows
    return timestamps, values


def calculate_mae(values_a: list, values_b: list) -> float:
    """
    Calculates Mean Absolute Error between two lists.
    Truncates to the shorter list if lengths differ.
    """
    length = min(len(values_a), len(values_b))
    if length == 0:
        raise ValueError("One or both files have no valid data rows.")

    total_error = sum(abs(a - b) for a, b in zip(values_a[:length], values_b[:length]))
    return total_error / length


def compare_files(label: str, file_a: str, file_b: str) -> tuple:
    """Loads two CSV files, prints MAE, and returns data for plotting."""
    print(f"\n--- {label} ---")

    # Check files exist
    for path in [file_a, file_b]:
        if not os.path.exists(path):
            print(f"  ERROR: File not found: {path}")
            return None

    timestamps_a, values_a = read_csv_columns(file_a)
    timestamps_b, values_b = read_csv_columns(file_b)

    print(f"  BallDataLogger rows : {len(values_a)}")
    print(f"  Subscriber rows     : {len(values_b)}")

    if len(values_a) != len(values_b):
        print(f"  WARNING: Row counts differ — truncating to {min(len(values_a), len(values_b))} rows for MAE calculation.")

    mae = calculate_mae(values_a, values_b)
    print(f"  MAE                 : {mae:.6f} m")

    return timestamps_a, values_a, timestamps_b, values_b, mae


def plot_axis(ax, timestamps_a, values_a, timestamps_b, values_b, mae, axis_label: str):
    """Plots BallDataLogger vs Subscriber on a given axes, with MAE in the title."""
    length = min(len(values_a), len(values_b))

    ax.plot(timestamps_a[:length], values_a[:length], label='BallDataLogger', linewidth=1.5)
    ax.plot(timestamps_b[:length], values_b[:length], label='Subscriber', linewidth=1.5, linestyle='--')

    # Shade the absolute error between the two lines
    ax.fill_between(
        timestamps_a[:length],
        values_a[:length],
        values_b[:length],
        alpha=0.2,
        color='red',
        label='Absolute Error'
    )

    ax.set_title(f'{axis_label} Position — MAE: {mae:.6f} m')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel(f'{axis_label} Position (m)')
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)


def main():
    # Calculate MAE and collect data for both axes
    result_x = compare_files(
        label="X Position MAE (BallDataLogger vs Subscriber)",
        file_a=BALL_DATA_LOGGER_X,
        file_b=SUBSCRIBER_X
    )
    result_y = compare_files(
        label="Y Position MAE (BallDataLogger vs Subscriber)",
        file_a=BALL_DATA_LOGGER_Y,
        file_b=SUBSCRIBER_Y
    )

    # Plotting
    fig, (ax_x, ax_y) = plt.subplots(2, 1, figsize=(12, 8))
    fig.suptitle('BallDataLogger vs Subscriber — Position Comparison', fontsize=14, fontweight='bold')

    if result_x:
        timestamps_a, values_a, timestamps_b, values_b, mae = result_x
        plot_axis(ax_x, timestamps_a, values_a, timestamps_b, values_b, mae, axis_label='X')
    else:
        ax_x.text(0.5, 0.5, 'X data unavailable', ha='center', va='center', transform=ax_x.transAxes)

    if result_y:
        timestamps_a, values_a, timestamps_b, values_b, mae = result_y
        plot_axis(ax_y, timestamps_a, values_a, timestamps_b, values_b, mae, axis_label='Y')
    else:
        ax_y.text(0.5, 0.5, 'Y data unavailable', ha='center', va='center', transform=ax_y.transAxes)

    plt.tight_layout()
    plt.savefig('logs/position_comparison.png', dpi=150, bbox_inches='tight')
    print("\nPlot saved to: logs/position_comparison.png")
    plt.show()


if __name__ == '__main__':
    main()
    
