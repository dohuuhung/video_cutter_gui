# Cài đặt ffmpeg
1. Tải file ffmpeg-8.0.1-essentials_build.zip từ https://www.gyan.dev/ffmpeg/builds/
2. Giải nén ffmpeg-8.0.1-essentials_build.zip
3. Add bin folder to environment varibale PATH: C:\path\to\ffmpeg\bin
4. Check with command in cmd: ffmpeg -version

# Build chương trình .exe
1. pip install pyinstaller
2. cd src
3. pyinstaller --onefile --windowed video_cutter_gui.py