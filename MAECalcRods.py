import pandas as pd
import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt


def get_timestamp_col(df, filepath):
    """Finds the timestamp column regardless of capitalisation."""
    for col in df.columns:
        if col.strip().lower() == 'timestamp':
            return col
    raise ValueError(f"No timestamp column found in {filepath}. Columns are: {list(df.columns)}")


def load_and_interpolate(file1, file2, value_col):
    df1 = pd.read_csv(file1, header=0)
    df2 = pd.read_csv(file2, header=0)

    t1 = df1.iloc[:, 0].values
    t2 = df2.iloc[:, 0].values
    v1 = df1.iloc[:, 1].values
    v2 = df2.iloc[:, 1].values

    t_start = max(t1[0], t2[0])
    t_end   = min(t1[-1], t2[-1])

    if t_start >= t_end:
        raise ValueError(f"No overlapping time range between {file1} and {file2}")

    mask1 = (t1 >= t_start) & (t1 <= t_end)
    t_common  = t1[mask1]
    v1_common = v1[mask1]

    interp_func = interp1d(t2, v2, kind='linear', bounds_error=False, fill_value='extrapolate')
    v2_interp = interp_func(t_common)

    return t_common, v1_common, v2_interp

def calculate_mae(v1, v2):
    return np.mean(np.abs(v1 - v2))


def plot_comparison(t, v1, v2, mae, label, unit, filename):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    fig.suptitle(f'{label}  —  MAE: {mae:.6f} {unit}', fontsize=13)

    ax1.plot(t, v1, label='DT', color='blue',   linewidth=1)
    ax1.plot(t, v2, label='Physical Table', color='orange', linewidth=1, linestyle='--')
    ax1.set_ylabel(f'Value ({unit})')
    ax1.set_title('DT vs Physical Table')
    ax1.legend()
    ax1.grid(True)

    ax2.plot(t, np.abs(v1 - v2), color='red', linewidth=1)
    ax2.axhline(mae, color='black', linestyle='--', linewidth=1, label=f'MAE = {mae:.6f}')
    ax2.set_ylabel(f'Absolute Error ({unit})')
    ax2.set_xlabel('Time (s)')
    ax2.set_title('Absolute Error Over Time')
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"Saved: {filename}")


def main():
    comparisons = [
        ('/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/BlueGoalieLinearPos.csv',   '/home/jacobrouse/Downloads/GoalieLinearPos.csv',   'Y_Pos',   'Goalie   Linear (Y)', 'm',   'MAE_Goalie_Linear.png'),
        ('/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/BlueDefenderLinearPos.csv', '/home/jacobrouse/Downloads/MidLinearPos.csv',       'Y_Pos',   'Defender Linear (Y)', 'm',   'MAE_Defender_Linear.png'),
        ('/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/BlueStrikerLinearPos.csv',  '/home/jacobrouse/Downloads/StrikerLinearPos.csv',   'Y_Pos',   'Striker  Linear (Y)', 'm',   'MAE_Striker_Linear.png'),
        ('/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/BlueGoalieAngularPos.csv',  '/home/jacobrouse/Downloads/GoalieAngPos.csv',       'Ang_Pos', 'Goalie   Angular',    'rad', 'MAE_Goalie_Angular.png'),
        ('/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/BlueDefenderAngularPos.csv','/home/jacobrouse/Downloads/MidAngular.csv',         'Ang_Pos', 'Defender Angular',    'rad','MAE_Defender_Angular.png'),
        ('/home/jacobrouse/ros2_ws/src/FooBot_pkg/src/BlueStrikerAngularPos.csv', '/home/jacobrouse/Downloads/StrikerAngularPos.csv',  'Ang_Pos', 'Striker  Angular',    'rad', 'MAE_Striker_Angular.png'),
    ]

    print(f"{'Measurement':<25} {'MAE':>10}")
    print("-" * 37)

    results = {}
    for file1, file2, col, label, unit, plot_file in comparisons:
        try:
            t, v1, v2 = load_and_interpolate(file1, file2, col)
            mae = calculate_mae(v1, v2)
            results[label] = mae
            print(f"{label:<25} {mae:>10.6f}  {unit}")
            plot_comparison(t, v1, v2, mae, label, unit, plot_file)
        except Exception as e:
            print(f"{label:<25} ERROR: {e}")

    results_df = pd.DataFrame(results.items(), columns=['Measurement', 'MAE'])
    results_df.to_csv('MAE_Results.csv', index=False)
    print("\nSaved: MAE_Results.csv")


if __name__ == '__main__':
    main()
