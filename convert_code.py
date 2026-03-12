import datetime

import cv2
import os

# Directory where your videos are stored
# input_video_dir = '/Volumes/Extreme SSD/dash_cam/DCIMB'  # Folder containing AVI videos
# output_video_dir = '/Volumes/Extreme SSD/B/'  # Folder where time-lapse videos will be saved

input_video_dir = '/Volumes/NO NAME/DCIM/DCIMA'  # Folder containing AVI videos
time_now = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
output_video_dir = '/Volumes/Extreme SSD/B/'  # Folder where time-lapse videos will be saved

# Ensure output directory exists
if not os.path.exists(output_video_dir):
    os.makedirs(output_video_dir)

# Speed factor for time-lapse (increase for faster time-lapse)
speed_factor = 4

# List all AVI files in the input directory
video_files = [f for f in os.listdir(input_video_dir) if f.endswith('.avi')]

# Prepare to join all time-lapse videos into a single video
final_output_path = os.path.join(output_video_dir, f'final_timelapse_{time_now}.mp4')

# List to store the time-lapse videos for concatenation
time_lapse_videos = []

# Process each video file to create time-lapse
for video_file in video_files:
    input_video_path = os.path.join(input_video_dir, video_file)
    print(video_file)
    # Open the video
    cap = cv2.VideoCapture(input_video_path)

    if not cap.isOpened():
        print(f"Error: Could not open video {video_file}")
        continue

    # Get video details
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Prepare output video file path for time-lapse
    time_lapse_video_path = os.path.join(output_video_dir, f"timelapse_{video_file[:-4]}.mp4")

    # Prepare to write the time-lapse video (with increased FPS for time-lapse)
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(time_lapse_video_path, fourcc, fps * speed_factor, (frame_width, frame_height))

    frame_count = 0

    # Read and process each frame
    while cap.isOpened():
        ret, frame = cap.read()

        if not ret:
            break

        # If frame count is a multiple of speed_factor, write the frame
        if frame_count % speed_factor == 0:
            out.write(frame)

        frame_count += 1

    # Release the video objects
    cap.release()
    out.release()

    print(f"Time-lapse video saved at: {time_lapse_video_path}")

    # Add the path to the list of time-lapse videos
    time_lapse_videos.append(time_lapse_video_path)

# Now concatenate all time-lapse videos into one
# Initialize the video writer with the correct frame width, height, and fps
if len(time_lapse_videos) > 0:
    first_video = time_lapse_videos[0]
    cap = cv2.VideoCapture(first_video)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    cap.release()

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(final_output_path, fourcc, fps, (frame_width, frame_height))

    # Process each video and append it to the final video
    for video in time_lapse_videos:
        cap = cv2.VideoCapture(video)

        while cap.isOpened():
            ret, frame = cap.read()

            if not ret:
                break

            out.write(frame)  # Write each frame to the final video

        cap.release()

    # Release the final output video writer
    out.release()
    print(f"All time-lapse videos combined into: {final_output_path}")

else:
    print("No time-lapse videos were generated.")
