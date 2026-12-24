
import subprocess
import sys

TOOLS = {
    "1": "video_planner.py",
    "2": "hook_generator.py",
    "3": "scene_planner.py",
    "4": "stickman_generator.py",
    "5": "voiceover_planner.py",
    "6": "shorts_planner.py",
    "7": "sound_effects_planner.py",
    "8": "subtitle_generator.py",
    "9": "story_generator.py",
    "10": "thumbnail_ideas.py",
    "11": "video_export_guide.py"
}

while True:
    print("\n==============================")
    print("   AI VIDEO CREATOR TOOLKIT")
    print("==============================")

    for number, filename in TOOLS.items():
        print(f"{number}. {filename.replace('.py', '').replace('_', ' ').title()}")

    print("0. Exit")

    choice = input("\nChoose a tool: ")

    if choice == "0":
        print("Thank you for using the toolkit!")
        break

    elif choice in TOOLS:
        print("\nLaunching tool...")
        subprocess.run([sys.executable, TOOLS[choice]])

    else:
        print("Invalid choice. Try again.")
        
