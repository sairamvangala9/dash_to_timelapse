import datetime
import cv2
import os
from concurrent.futures import ThreadPoolExecutor, as_completed

# Input/output directories
input_video_dir = '/Users/sr/Downloads/CH1'
time_now = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
output_video_dir = '/Volumes/Extreme SSD/B/'

# Ensure output directory exists
os.makedirs(output_video_dir, exist_ok=True)

# Speed factor for time-lapse
speed_factor = 4

# List all MP4 files in the input directory
video_files = [f for f in os.listdir(input_video_dir) if f.lower().endswith(('.avi', '.mp4'))]

# Prepare final output path
final_output_path = os.path.join(output_video_dir, f'final_timelapse_{time_now}.mp4')

# Function to process a single video into a time-lapse
def process_video(video_file):
    input_video_path = os.path.join(input_video_dir, video_file)

    cap = cv2.VideoCapture(input_video_path)
    if not cap.isOpened():
        print(f"❌ Error: Could not open {video_file}")
        return None

    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Output path
    time_lapse_video_path = os.path.join(output_video_dir, f"timelapse_{video_file[:-4]}.mp4")

    # Writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(time_lapse_video_path, fourcc, fps * speed_factor, (frame_width, frame_height))

    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % speed_factor == 0:
            out.write(frame)

        frame_count += 1

    cap.release()
    out.release()

    print(f"✅ Time-lapse saved: {time_lapse_video_path}")
    return time_lapse_video_path

# Process videos in parallel
results = []
with ThreadPoolExecutor(max_workers=6) as executor:
    future_to_video = {executor.submit(process_video, video): video for video in video_files}

    for future in as_completed(future_to_video):
        result = future.result()
        if result:
            results.append((future_to_video[future], result))  # (original filename, output path)

# Sort results by original filename so concat order is preserved
time_lapse_videos = [r[1] for r in sorted(results, key=lambda x: x[0])]

# Concatenate results
if time_lapse_videos:
    first_video = time_lapse_videos[0]
    cap = cv2.VideoCapture(first_video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(final_output_path, fourcc, fps, (frame_width, frame_height))

    for video in time_lapse_videos:
        cap = cv2.VideoCapture(video)
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            out.write(frame)
        cap.release()

    out.release()
    print(f"🎉 Final video created: {final_output_path}")
else:
    print("⚠️ No time-lapse videos were generated.")
