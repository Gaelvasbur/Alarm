import datetime
import os
import time
import webbrowser


def set_youtube_alarm(alarm_time):
    links_file = "lista_alarma.txt"

    # NOTE: Fix the indentation error here if needed
    if not os.path.exists(links_file):
        print(f"Error: Cannot find the file {links_file}")
        return

    print(f"Alarm set for {alarm_time}. Waiting...")

    while True:
        now = datetime.datetime.now().strftime("%I:%M %p")

        if now.upper() == alarm_time.upper():
            print("Time to wake up! Opening YouTube...")

            # 2. Open the file and read the content
            with open(links_file, "r") as f:
                # .read() reads all content and .strip() removes extra spaces
                link = f.read().strip()

            if link:
                webbrowser.open(link)
            else:
                print("The file is empty, there is no link to open.")

            break

        # 3. 1-second pause to prevent CPU overload
        time.sleep(1)


set_youtube_alarm("03:51 pm")
