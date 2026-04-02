import os
import subprocess

formats = {
    "1": "mp3",
    "2": "m4a",
    "3": "ogg",
    "4": "ogx",
    "5": "aac",
    "6": "ac3"
}

def get_audio_files(path):
    if os.path.isfile(path):
        return [path]

    elif os.path.isdir(path):
        files = []
        for file in os.listdir(path):
            full_path = os.path.join(path, file)
            if os.path.isfile(full_path):
                files.append(full_path)
        return files

    return []


def confirm_overwrite(path):
    if os.path.exists(path):
        choice = input(f"⚠️ File {path} already exists. Overwrite? (y/n): ")
        return choice.lower() == "y"
    return True


def convert_audio(input_path, output_format, bitrate):
    output_path = os.path.splitext(input_path)[0] + "." + output_format

    if not confirm_overwrite(output_path):
        print(f"⏭ Skipped: {input_path}")
        return

    command = [
        "ffmpeg",
        "-y",
        "-i", input_path,
        "-b:a", bitrate,
        output_path
    ]

    try:
        process = subprocess.Popen(
            command,
            stderr=subprocess.PIPE,
            universal_newlines=True
        )

        print(f"\n🎵 Converting: {os.path.basename(input_path)}")

        for line in process.stderr:
            if "time=" in line:
                time_part = line.split("time=")[-1].split(" ")[0]
                print(f"\r⏳ {time_part}", end="")

        process.wait()

        if process.returncode == 0:
            print(f"\n✅ Done: {output_path}")
        else:
            print(f"\n❌ Error converting: {input_path}")

    except Exception as e:
        print(f"❌ Error: {e}")


def show_help():
    print("""
📘 HOW TO USE:

1. Enter path to a file OR folder
2. Select output format
3. Enter bitrate (or press Enter for default)
4. Wait for conversion

Supported formats: mp3, m4a, ogg, ogx, aac, ac3
""")


def main():
    print("=== Audio Converter CLI ===")

    help_choice = input("Show help? (y/n): ")
    if help_choice.lower() == "y":
        show_help()

    path = input("\nEnter file or folder path:\n")

    files = get_audio_files(path)

    if not files:
        print("❌ No files found")
        return

    print("\nSelect output format:")
    for key, value in formats.items():
        print(f"{key}. {value}")

    choice = input("\n")

    if choice not in formats:
        print("❌ Invalid choice")
        return

    bitrate = input("\nEnter bitrate (e.g. 192k, 320k) [default 192k]: ")
    if not bitrate:
        bitrate = "192k"

    print(f"\n🚀 Files found: {len(files)}")
    print("Starting conversion...\n")

    for file in files:
        convert_audio(file, formats[choice], bitrate)

    print("\n🎉 All done!")
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
