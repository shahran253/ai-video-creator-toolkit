
def video_production_checklist():

    tasks = [
        "Choose an interesting video topic",
        "Write an engaging script",
        "Prepare scene-by-scene visuals",
        "Create animation prompts",
        "Record or generate voiceover",
        "Add background music",
        "Add sound effects",
        "Create subtitles",
        "Design an attractive thumbnail",
        "Check video quality",
        "Export the final video",
        "Upload to YouTube"
    ]

    print("\nVIDEO PRODUCTION CHECKLIST")
    print("--------------------------")

    for number, task in enumerate(tasks, 1):
        print(f"[ ] {number}. {task}")

    print("\nYour video is ready for production!")


video_production_checklist()
