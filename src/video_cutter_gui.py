import tkinter as tk
from tkinter import ttk
from tkinter import filedialog, messagebox
import subprocess
import os

def parse_time_to_seconds(time_str):
    """Chuyển hh:mm:ss hoặc mm:ss thành giây"""
    parts = [int(p) for p in time_str.split(":")]

    if len(parts) == 2:  # mm:ss
        m, s = parts
        return m * 60 + s
    elif len(parts) == 3:  # hh:mm:ss
        h, m, s = parts
        return h * 3600 + m * 60 + s
    else:
        raise ValueError("Sai định dạng thời gian: dùng mm:ss hoặc hh:mm:ss")
    

def cut_video_ffmpeg(input_file, timeline, output_file):
    start_str, end_str = timeline.split("-")
    start = parse_time_to_seconds(start_str)
    end = parse_time_to_seconds(end_str)
    duration = end - start

    if duration <= 0:
        raise ValueError("Thời gian không hợp lệ: start >= end")

    cmd = [
        "ffmpeg",
        "-ss", str(start),
        "-i", input_file,
        "-t", str(duration),
        "-c:v", "copy",
        "-c:a", "copy",
        output_file,
        "-y"
    ]

    subprocess.run(cmd, check=True)

def select_input():
    file_path = filedialog.askopenfilename(filetypes=[("MP4 files", "*.mp4")])
    entry_input.delete(0, tk.END)
    entry_input.insert(0, file_path)

# def select_output():
#     file_path = filedialog.asksaveasfilename(defaultextension=".mp4",
#                                              filetypes=[("MP4 files", "*.mp4")])
#     entry_output.delete(0, tk.END)
#     entry_output.insert(0, file_path)

def select_output_folder():
    folder_path = filedialog.askdirectory()  # Chọn folder
    if folder_path:
        entry_output.delete(0, tk.END)
        entry_output.insert(0, folder_path)

selected_cut_program = None
def cut_video():
    input_path = entry_input.get()
    output_path = entry_output.get()
    timelines = entry_times.get("1.0", "end-1c")

    filename = os.path.basename(input_path)
    name, ext = os.path.splitext(filename)

    if not os.path.exists(output_path):
        os.makedirs(output_path)
        print(f"Đã tạo thư mục: {output_path}")
    else:
        print(f"Thư mục đã tồn tại: {output_path}")

    timeline_list = timelines.split('\n')
    if selected_cut_program == "ffmpeg":
        cnt = 1
        for time_line in timeline_list:
            new_filename = f"{name}_{cnt}{ext}"
            output_file = os.path.join(output_path, new_filename)
            cut_video_ffmpeg(input_path, time_line, output_file)
            cnt += 1
    
    # print(f"input_path = {input_path}\n")
    # print(f"output_path = {output_path}\n")
    # print(f"timelines = {timelines}\n")
    # print(f"timeline_list = {timeline_list}\n")
    # print(f"selected_cut_program = {selected_cut_program}\n")
    
root = tk.Tk()
root.title("Video Cutter")

cut_program_options = ["ffmpeg"]
cut_program = ttk.Combobox(root, values=cut_program_options, state="readonly")
cut_program.current(0)   # đặt giá trị mặc định (720p)
cut_program.pack(pady=10)

selected_cut_program = cut_program.get()

tk.Label(root, text="File video gốc:").pack()
entry_input = tk.Entry(root, width=50)
entry_input.pack()
tk.Button(root, text="Chọn file video để cắt", command=select_input).pack()

tk.Label(root, text="Thời gian (HH:MM:SS-HH:MM:SS):").pack()
entry_times = tk.Text(root, width=50, height=25)  # height = số dòng
entry_times.pack()

tk.Label(root, text="Folder video xuất ra:").pack()
entry_output = tk.Entry(root, width=50)
entry_output.pack()
tk.Button(root, text="Chọn folder để lưu video", command=select_output_folder).pack()

tk.Button(root, text="Cắt video", command=cut_video).pack(pady=10)

root.mainloop()