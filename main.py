
def show_menu():
    print("\n================================")
    print("      AI VIDEO CREATOR TOOLKIT")
    print("================================")
    print("1. Video Planner")
    print("2. Hook Generator")
    print("3. Scene Planner")
    print("4. Stickman Prompt Generator")
    print("5. Voiceover Planner")
    print("6. YouTube Shorts Planner")
    print("7. Sound Effects Planner")
    print("8. Subtitle Generator")
    print("9. Story Generator")
    print("10. Thumbnail Ideas")
    print("11. Video Production Checklist")
    print("0. Exit")

while True:
    show_menu()

    choice = input("\nChoose a tool (0-11): ")

    if choice == "0":
        print("Thank you for using the toolkit!")
        break

    elif choice in [str(i) for i in range(1, 12)]:
        print("\nYou selected option", choice)
        print("Tool integration is coming next!")

    else:
        print("Invalid choice. Try again.")
      
