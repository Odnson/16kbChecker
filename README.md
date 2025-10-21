# 16KB Checker ELF

A Python tool to check the page alignment of shared object (.so) libraries in Android APK files. This tool helps verify if the libraries are built with 16KB page size support, which is important for Android devices with 16KB page size.

## Description

This script extracts shared libraries from an APK file and checks their ELF headers to determine the page alignment (p_align). It reports whether each library is compatible with 16KB page size (16384 bytes) or still using the older 4KB page size (4096 bytes).

## Features

- Extracts all .so files from an APK
- Parses ELF headers to read page alignment
- Supports both 32-bit and 64-bit ELF files
- Provides clear output with ✅ for 16KB compatible and ⚠️ for 4KB

## Requirements

- Python 3.x
- No external dependencies (uses only standard library)

## Installation

1. Clone or download this repository
2. Ensure Python 3.x is installed on your system
3. No additional installation steps required

## Usage

1. Place your APK file in the same directory as the script
2. Edit the `APK_PATH` variable in `16kbcheckerELF.py` to point to your APK file:
   ```python
   APK_PATH = "your-app.apk"  # Replace with your APK filename
   ```
3. Run the script:
   ```bash
   python 16kbcheckerELF.py
   ```

## Output Example

```
===== PAGE SIZE CHECK RESULTS =====
libnative.so                 | arm64-v8a       | 16384 (16KB ✅)
libcrypto.so                 | armeabi-v7a     | 4096 (4KB ⚠️)
```

## How it Works

The script:
1. Extracts all files from the APK to a temporary directory
2. Scans for .so files in the extracted lib directories
3. Parses the ELF header of each .so file to read the p_align value from PT_LOAD segments
4. Reports the page alignment for each library

## License

This project is open source. Feel free to use and modify as needed.