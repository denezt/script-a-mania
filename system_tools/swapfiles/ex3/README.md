# Swapfile Manager

## Requirements
* Python v3.14+
* astral-uv 0.13.0+

## Overview

This project provides a Python script (`swap_mgr/main.py`) that automatically creates and activates swap files on Linux systems. Swap files are used to temporarily swap the root filesystem with a partition, allowing applications to access data on a different partition without modifying the root filesystem.

The script is designed to be used via the `uv` tool, as indicated in the usage message: `uv run swap-mgr <size_GB> <swap_file>`.

## Features

- **Automatic swap file creation**: Creates a swap file of a specified size using `dd` with 1MB blocks
- **Permissions management**: Sets appropriate read/write permissions on the swap file using `os.chmod` and `mkswap`
- **Swap file activation**: Activates the swap file using `swapon`
- **Cleanup capability**: Removes existing swap files using `sudo swapoff` and `os.remove`
- **Command-line interface**: Parses arguments for size in gigabytes and the swap file path

## Usage

The script is intended to be run via the `uv` tool:

```bash
uv run swap-mgr <size_GB> <swap_file>
```

Example:
```bash
uv run swap-mgr 10 /path/to/swap_file
```

Where:
- `<size_GB>` is the size of the swap file in gigabytes (e.g., 10 for 10 GB)
- `<swap_file>` is the path to the swap file to create/activate

## Installation

The script is part of the `swapfiles` package. To install it, run:

```bash
pip install uv
```

Then install the swap file manager:

```bash
uv install swap-mgr
```

## Installation Requirements

- Linux system with swap files support
- `uv` tool (available in most Linux distributions)
- `sudo` access to modify file permissions

## How It Works

### 1. Cleanup Function
The `cleanup()` function removes an existing swap file:
- Checks if the swap file exists
- Removes it using `sudo swapoff`
- Deletes the file using `os.remove`
- Prints confirmation message

### 2. Create Swap File Function
The `create_swapfile()` function creates a swap file:
- Converts GB to bytes: `size_bytes = size_GB * 1024`
- Creates the swap file using `dd` with 1MB blocks
- Sets permissions: `os.chmod(swap_file, stat.S_IRUSR | stat.S_IWUSR)`
- Activates the swap file using `mkswap`
- Exits with error if the swap file doesn't exist

### 3. Activate Swap File Function
The `activate_swap_file()` function activates the swap file:
- Prints activation message
- Activates the swap file using `sudo swapon`
- Prints activation confirmation

### 4. Main Function
The `main()` function:
- Prints argument count
- Validates that at least 2 arguments are provided
- Parses `size_GB` and `swap_file` from command-line arguments
- Calls `cleanup()`, `create_swapfile()`, and `activate_swap_file()`
- Exits with usage error if fewer than 2 arguments provided

## Command Line Arguments

The script accepts two positional arguments:
1. `size_GB` - Size of the swap file in gigabytes (e.g., 10 for 10 GB)
2. `swap_file` - Path to the swap file to create/activate

Example:
```bash
uv run swap-mgr 10 /path/to/swap_file
```

## Output

The script prints the following messages:
- Usage message when arguments are insufficient
- Confirmation when a swap file is created
- Permission change confirmation when permissions are set
- Activation confirmation when the swap file is activated

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please follow the project's contribution guidelines.

## Dependencies

- `uv` - The tool used to install the swap file manager
- `os` - Standard library for file operations
- `stat` - Standard library for file permissions
- `subprocess` - Standard library for executing shell commands
- `sys` - Standard library for system-specific parameters
- `pathlib` - Standard library for path operations

## Author

- **Author**: Richard Jackson
- **Date**: 2026-11-07

## License

MIT License
