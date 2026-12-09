import time
import psutil

def monitor_cpu(threshold: float = 80.0, interval: float = 1.0):
    """
    Continuously monitors CPU usage and alerts when usage exceeds the threshold.
    """
    print("Monitoring CPU usage...")

    try:
        while True:
            # interval=1 blocks for 1 second to calculate accurate CPU usage
            cpu_usage = psutil.cpu_percent(interval=interval)

            if cpu_usage > threshold:
                print(f"Alert! CPU usage exceeds threshold: {cpu_usage}%")

    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
    except psutil.Error as e:
        print(f"System monitoring error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    CPU_THRESHOLD = 80.0
    monitor_cpu(threshold=CPU_THRESHOLD)
