"""System Health Snapshot

Scans a folder and prints a report showing disk usage, the folder's total
size, and the five largest files. A one-line summary of each run is appended
to health_log.txt next to this script.

Usage:
    python system_health_snapshot.py
"""

import os
import shutil
from datetime import datetime


# 1. Convert bytes into readable sizes
def human_size(num_bytes):
    units = ["B", "KB", "MB", "GB", "TB"]

    size = float(num_bytes)

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"


# 2. Get disk information
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)

    return total, used, free


# 3. Calculate the total size of a folder
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):

        for name in files:
            file_path = os.path.join(root, name)

            try:
                total_size += os.path.getsize(file_path)

            except OSError:
                continue

    return total_size


# 4. Find the largest files
def largest_files(path, n=5):
    files_list = []

    for root, dirs, files in os.walk(path):

        for name in files:
            file_path = os.path.join(root, name)

            try:
                size = os.path.getsize(file_path)

                files_list.append((size, file_path))

            except OSError:
                continue

    # Arrange files from largest to smallest
    files_list.sort(reverse=True)

    return files_list[:n]


# 5. Generate the system health report
def system_report(path):

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total, used, free = disk_usage(path)

    size = folder_size(path)

    free_percentage = (free / total) * 100

    biggest = largest_files(path, 5)

    print("\n" + "=" * 50)
    print("          SYSTEM HEALTH SNAPSHOT")
    print("=" * 50)

    print(f"Date and Time: {timestamp}")

    print("\nDISK INFORMATION")
    print("-" * 50)

    print(f"Total Disk Space: {human_size(total)}")
    print(f"Used Disk Space:  {human_size(used)}")
    print(f"Free Disk Space:  {human_size(free)}")
    print(f"Free Disk:        {free_percentage:.2f}%")

    print("\nFOLDER INFORMATION")
    print("-" * 50)

    print(f"Scanned Folder: {path}")
    print(f"Folder Size:    {human_size(size)}")

    print("\nTOP 5 LARGEST FILES")
    print("-" * 50)

    if biggest:
        for index, (file_size, file_path) in enumerate(biggest, 1):

            print(
                f"{index}. {os.path.basename(file_path)} "
                f"({human_size(file_size)})"
            )

            print(f"   Location: {file_path}")

    else:
        print("No accessible files found.")

    print("\n" + "=" * 50)
    print("          SCAN COMPLETED")
    print("=" * 50)

    # Save one summary line to the log file
    log_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "health_log.txt"
    )

    with open(log_path, "a", encoding="utf-8") as log:

        log.write(
            f"{timestamp} | "
            f"Free Disk: {free_percentage:.2f}% | "
            f"Folder Size: {human_size(size)}\n"
        )

    print("\nHealth report saved to health_log.txt")


# 6. Main program
def main():

    print("WELCOME TO SYSTEM HEALTH SNAPSHOT")

    path = input(
        "\nEnter the folder you want to scan "
        "(Press Enter for current folder): "
    ).strip()

    if not path:
        path = os.getcwd()

    path = os.path.abspath(os.path.expanduser(path))

    if not os.path.isdir(path):

        print("\nError: The folder does not exist.")
        print("Please enter a valid folder path.")

        return

    try:
        system_report(path)

    except OSError as error:
        print(f"\nUnable to complete the system scan: {error}")


# Run the program
if __name__ == "__main__":
    main()
