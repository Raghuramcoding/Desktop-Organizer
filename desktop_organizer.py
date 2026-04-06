import os
import shutil
from tkinter import Tk, Label, Entry, Button, messagebox, filedialog

def select_directory(label):
    directory = filedialog.askdirectory()
    if directory:
        label.config(text=directory)
        return directory
    return None

def organize_desktop():
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    
    # Create necessary directories
    image_dir = os.path.join(desktop_path, "Images")
    documents_dir = os.path.join(desktop_path, "Documents")
    videos_dir = os.path.join(desktop_path, "Videos")
    music_dir = os.path.join(desktop_path, "Music")
    archives_dir = os.path.join(desktop_path, "Archives")
    
    if not os.path.exists(image_dir):
        os.makedirs(image_dir)
    if not os.path.exists(documents_dir):
        os.makedirs(documents_dir)
    if not os.path.exists(videos_dir):
        os.makedirs(videos_dir)
    if not os.path.exists(music_dir):
        os.makedirs(music_dir)
    if not os.path.exists(archives_dir):
        os.makedirs(archives_dir)
    
    # File types to organize
    file_types = {
        '.jpg': image_dir,
        '.png': image_dir,
        '.gif': image_dir,
        '.mp4': videos_dir,
        '.avi': videos_dir,
        '.mov': videos_dir,
        '.mp3': music_dir,
        '.wav': music_dir,
        '.zip': archives_dir,
        '.rar': archives_dir,
        '.pdf': documents_dir,
        '.docx': documents_dir,
        '.xlsx': documents_dir
    }
    
    # Move files from desktop to respective folders
    for filename in os.listdir(desktop_path):
        file_extension = os.path.splitext(filename)[1].lower()
        if file_extension in file_types:
            source_file = os.path.join(desktop_path, filename)
            destination_file = os.path.join(file_types[file_extension], filename)
            shutil.move(source_file, destination_file)
    
    messagebox.showinfo("Success", "Desktop files have been organized!")

def main():
    root = Tk()
    root.title("Desktop Organizer")

    Label(root, text="Image Directory:").grid(row=0, column=0, padx=10, pady=5)
    image_dir_label = Label(root, text="", width=40)
    image_dir_label.grid(row=0, column=1, padx=10, pady=5)
    Button(root, text="Select Directory", command=lambda: select_directory(image_dir_label)).grid(row=0, column=2, padx=10, pady=5)

    Label(root, text="Documents Directory:").grid(row=1, column=0, padx=10, pady=5)
    documents_dir_label = Label(root, text="", width=40)
    documents_dir_label.grid(row=1, column=1, padx=10, pady=5)
    Button(root, text="Select Directory", command=lambda: select_directory(documents_dir_label)).grid(row=1, column=2, padx=10, pady=5)

    Label(root, text="Videos Directory:").grid(row=2, column=0, padx=10, pady=5)
    videos_dir_label = Label(root, text="", width=40)
    videos_dir_label.grid(row=2, column=1, padx=10, pady=5)
    Button(root, text="Select Directory", command=lambda: select_directory(videos_dir_label)).grid(row=2, column=2, padx=10, pady=5)

    Label(root, text="Music Directory:").grid(row=3, column=0, padx=10, pady=5)
    music_dir_label = Label(root, text="", width=40)
    music_dir_label.grid(row=3, column=1, padx=10, pady=5)
    Button(root, text="Select Directory", command=lambda: select_directory(music_dir_label)).grid(row=3, column=2, padx=10, pady=5)

    Label(root, text="Archives Directory:").grid(row=4, column=0, padx=10, pady=5)
    archives_dir_label = Label(root, text="", width=40)
    archives_dir_label.grid(row=4, column=1, padx=10, pady=5)
    Button(root, text="Select Directory", command=lambda: select_directory(archives_dir_label)).grid(row=4, column=2, padx=10, pady=5)

    Button(root, text="Organize Desktop", command=organize_desktop).grid(row=5, column=1, padx=10, pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
