"""
swapfile_manager.py - Automatically create and activate a swap file
"""
import os
import stat
import subprocess
import sys
from pathlib import Path

def cleanup(swap_file: str) -> None:
    if os.path.exists(swap_file):
        subprocess.run(['sudo','swapoff', swap_file])
        os.remove(swap_file)
        print(f"Cleaned Up: {swap_file}")

def create_swapfile(size_GB: int, swap_file: str) -> None:
    """Create a swap file of the specified size."""
    size_bytes = size_GB * 1024  # Convert GB to bytes
    print(f"Creating swap file of size {size_GB}GB at {swap_file}...")
    subprocess.run(
        [
            "dd", "if=/dev/zero", f"of={swap_file}", "bs=1M", f"count={str(size_bytes)}", 
        ],
        check=True,
    )
    if os.path.exists(swap_file):
        mode = stat.S_IRUSR | stat.S_IWUSR
        os.chmod(swap_file, mode)
        print(f"Permissions for '{swap_file}' changed to {oct(mode)}")
        subprocess.run(['sudo','mkswap', swap_file])
    else:
        exit(1)
    print(f"Swap file created: {swap_file}")

def activate_swap_file(swap_file: str) -> None:
    """Activate the swap file."""
    print(f"Activating swap file: {swap_file}...")
    # Change Owner
    subprocess.run(['sudo','chown','root:root', swap_file])
    subprocess.run(
        ['sudo','swapon', swap_file],
        check=True,
    )
    print(f"Swap file activated: {swap_file}")

def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: uv run swap-mgr <size_GB> <swap_file>")
        sys.exit(1)
    size_GB = int(sys.argv[1])
    swap_file = sys.argv[2]
    cleanup(swap_file)
    create_swapfile(size_GB, swap_file)
    activate_swap_file(swap_file)

if __name__ == "__main__":
    main()