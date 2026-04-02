**Audio Converter CLI (Python + FFmpeg)**

---

## Description

Audio Converter CLI is a command-line tool written in Python that allows users to convert audio files into different formats using FFmpeg. The program supports both single file conversion and batch processing of entire folders. It provides basic progress feedback, configurable bitrate, and safe overwrite handling.

---

## Features

* Conversion of a single file or multiple files in a directory
* Supported output formats: mp3, m4a, ogg, ogx, aac, ac3
* Configurable audio bitrate (e.g., 128k, 192k, 320k)
* Confirmation prompt before overwriting existing files
* Basic progress display during conversion
* Cross-platform support (Windows and Linux)

---

## Requirements

* Python 3.x
* FFmpeg installed and available in system PATH

---

## Installation

### Linux

1. Install FFmpeg using your package manager:

   Debian/Ubuntu:
   sudo apt install ffmpeg

   Arch Linux:
   sudo pacman -S ffmpeg

   Fedora:
   sudo dnf install ffmpeg

2. Verify installation:
   ffmpeg -version

3. Ensure Python 3 is installed:
   python3 --version

---

### Windows

1. Download FFmpeg from the official website:
   https://ffmpeg.org/download.html

2. Extract the archive to a directory, for example:
   C:\ffmpeg

3. Add FFmpeg to system PATH:

   * Open Start Menu and search for "Environment Variables"
   * Open "Edit the system environment variables"
   * Click "Environment Variables"
   * Under "System variables", find "Path" and click "Edit"
   * Add the following path:
     C:\ffmpeg\bin

4. Verify installation in Command Prompt:
   ffmpeg -version

5. Ensure Python is installed:
   python --version

---

## Usage

1. Run the script:
   python converter.py

2. Optionally display help information when prompted.

3. Enter a path to a file or a directory.

4. Select the desired output format from the list.

5. Enter the desired bitrate or press Enter to use the default value (192k).

6. Wait for the conversion process to complete.

---

## Example

Input:
/home/user/music/song.wav

Output:
/home/user/music/song.mp3

---

## Notes

* When a directory is provided, all files inside it will be processed
* The program does not recursively process subdirectories
* Existing output files will trigger an overwrite confirmation prompt
* FFmpeg must be properly installed and accessible via PATH

---

## License

This project is provided as-is for educational and practical use.
