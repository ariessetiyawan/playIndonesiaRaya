import pygame
import schedule
import threading
import time
import os
import sys
from datetime import datetime, timezone,timedelta,date

def add_seconds_to_time(t: time, seconds: int) -> time:
    dummy_datetime = datetime.combine(date.today(), t)
    new_datetime = dummy_datetime + timedelta(seconds=seconds)
    return new_datetime.strftime("%Y-%m-%d %H:%M:%S")
def get_current_timestamp_str(format_str="%Y-%m-%d %H:%M:%S"):
    try:
        now = datetime.now()
        return now.strftime(format_str)
    except Exception as e:
        return f"Error formatting timestamp: {e}"
# Function to play music in background
def play_music(file_path):
    try:
        if not os.path.exists(file_path):
            print(f"Error: File '{file_path}' not found.")
            return
        pygame.mixer.init()
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        print(f"Playing: {file_path}")
    except Exception as e:
        print(f"Error playing music: {e}")

# Function to run scheduled jobs in a separate thread
def run_schedule():
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    
    print("Script name:", sys.argv[0])
    if len(sys.argv) > 2:
        print("Music File:", sys.argv[1:][0])
        print("Waktu:", sys.argv[2:][0])
    music_file = "audio.mp3"
    schedule.every().day.at("10:00").do(lambda: play_music(music_file))
    if len(sys.argv) == 2:
        music_file = sys.argv[1:]
        
    if len(sys.argv) == 3:
        music_file = sys.argv[1:]
        waktu=sys.argv[2:]
        if waktu[0]=="now" or waktu[0]=="saiki":
            secs = 5  # Example seconds since epoch
            current_time = datetime.now().time()
            dt_utc = add_seconds_to_time(current_time, secs) # Add 5 minutes
            cc=dt_utc.split(" ")[1]
            schedule.every().day.at(cc).do(lambda: play_music(music_file[0]))
        else:
            ss=sys.argv[2:][0]
            schedule.every().day.at(ss).do(lambda: play_music(music_file[0]))
    
    # Start schedule in background thread
    schedule_thread = threading.Thread(target=run_schedule, daemon=True)
    schedule_thread.start()

    print("Music scheduler running. Press Ctrl+C to exit.")
    try:
        while True:
            time.sleep(1)  # Keep main thread alive
    except KeyboardInterrupt:
        print("\nExiting...")
        pygame.mixer.music.stop()
        sys.exit(0)
