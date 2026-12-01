
import sqlite3

# Database connection
con = sqlite3.connect('youtube_videos.db')
cur = con.cursor()

# Create table
cur.execute('''
    CREATE TABLE IF NOT EXISTS videos(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        time TEXT NOT NULL
    )
''')

con.commit()


# 1. List videos
def list_videos():
    cur.execute("SELECT * FROM videos")

    for row in cur.fetchall():
        print(row)


# 2. Add videos
def add_videos(name, time):
    cur.execute(
        "INSERT INTO videos (name, time) VALUES (?, ?)",
        (name, time)
    )
    con.commit()
    print("Video added successfully!")


# 3. Update videos
def update_videos(video_id, new_name, new_time):
    cur.execute(
        "UPDATE videos SET name = ?, time = ? WHERE id = ?",
        (new_name, new_time, video_id)
    )
    con.commit()
    print("Video updated successfully!")


# 4. Delete videos
def delete_videos(video_id):
    cur.execute(
        "DELETE FROM videos WHERE id = ?",
        (video_id,)
    )
    con.commit()
    print("Video deleted successfully!")


# Main function
def main():

    while True:

        print("\nYouTube Manager App")
        print("1. List all videos")
        print("2. Add videos")
        print("3. Update videos")
        print("4. Delete videos")
        print("5. Exit app")

        choice = input("Enter your choice: ")

        if choice == '1':
            list_videos()

        elif choice == '2':
            name = input("Enter video name: ")
            time = input("Enter video time: ")
            add_videos(name, time)

        elif choice == '3':
            video_id = int(input("Enter video ID to update: "))
            name = input("Enter new video name: ")
            time = input("Enter new video time: ")
            update_videos(video_id, name, time)

        elif choice == '4':
            video_id = int(input("Enter video ID to delete: "))
            delete_videos(video_id)

        elif choice == '5':
            print("Exiting app...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
    con.close()
