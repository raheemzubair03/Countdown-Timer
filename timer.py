import time

def countdown_timer(seconds):
    """Runs a countdown timer for the given number of seconds."""
    if seconds <= 0:
        print("Please enter a positive number of seconds.")
        return

    try:
        while seconds:
            mins, secs = divmod(seconds, 60)  # Convert to minutes and seconds
            timer_display = f"{mins:02d}:{secs:02d}"
            print(timer_display, end="\r")  # Overwrite the same line
            time.sleep(1)  # Wait for 1 second
            seconds -= 1

        print("00:00\nTime's up!")  # Final message
    except KeyboardInterrupt:
        print("\nTimer interrupted by user.")

if __name__ == "__main__":
    try:
        user_input = input("Enter countdown time in seconds: ").strip()
        if not user_input.isdigit():
            raise ValueError("Invalid input. Please enter a positive integer.")

        total_seconds = int(user_input)
        countdown_timer(total_seconds)

    except ValueError as e:
        print(e)
