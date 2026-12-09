import moviepy as mpy
import os
import numpy as np

# The 7 clips specified by the user
clips_info = [
    {'file': 'DJI_0115.MP4', 'duration': 4.91},
    {'file': 'DJI_0136.MP4', 'duration': 173.42},
    {'file': 'DJI_0177.MP4', 'duration': 16.23},
    {'file': 'DJI_0202.MP4', 'duration': 16.98},
    {'file': 'DJI_0217.MP4', 'duration': 67.41},
    {'file': 'DJI_0226.MP4', 'duration': 15.17},
    {'file': 'DJI_0229.MP4', 'duration': 5.56}
]

base = r'D:\blog'
target_duration = 30  # seconds (middle of 25-35 range)
output_path = r'D:\claude\bts_reel.mp4'

print("=" * 60)
print("ANALYZING AND SELECTING CLIPS")
print("=" * 60)

# Open all clips and select segments
segments = []
for i, clip_info in enumerate(clips_info):
    clip_path = os.path.join(base, clip_info['file'])
    print(f"\n{clip_info['file']} ({clip_info['duration']:.2f}s): ", end="")

    if not os.path.exists(clip_path):
        print("FILE NOT FOUND - skipping")
        continue

    try:
        clip = mpy.VideoFileClip(clip_path)
        # Select the middle portion for BTS content
        seg_start = clip.duration * 0.1
        seg_end = clip.duration * 0.9
        segments.append({
            'clip': clip,
            'seg_start': seg_start,
            'seg_end': seg_end,
            'index': i,
            'file': clip_info['file']
        })
        print(f"selected segment [{seg_start:.2f}s-{seg_end:.2f}s]")
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}")

print(f"\n{'=' * 60}")
print(f"SELECTED {len(segments)} CLIPS FOR REEL")
print(f"{'=' * 60}")

# Calculate total available time and proportionally trim to target
total_available = sum(s['seg_end'] - s['seg_start'] for s in segments)
print(f"Total available from selected segments: {total_available:.2f}s")
print(f"Target duration: {target_duration}s")
ratio = target_duration / total_available
print(f"Ratio: {ratio:.4f}")

# Trim each segment proportionally
for s in segments:
    clip = s['clip']
    original_len = s['seg_end'] - s['seg_start']
    trimmed_len = original_len * ratio
    # Keep middle of original selection
    seg_mid = (s['seg_start'] + s['seg_end']) / 2
    new_start = seg_mid - trimmed_len / 2
    new_end = seg_mid + trimmed_len / 2
    # Clamp to valid range
    new_start = max(0, min(new_start, clip.duration - trimmed_len))
    new_end = new_start + trimmed_len

    s['trimmed_start'] = new_start
    s['trimmed_end'] = new_end
    print(f"Clip {s['index']} ({s['file']}): trimmed [{new_start:.2f}s-{new_end:.2f}s], length={trimmed_len:.2f}s")

# Extract sub-clips
subclippeds = []
for s in segments:
    clip = s['clip']
    sub = clip.subclipped(s['trimmed_start'], s['trimmed_end'])
    subclippeds.append(sub)
    print(f"Extracted from {s['file']}: {s['trimmed_start']:.2f}s - {s['trimmed_end']:.2f}s ({s['trimmed_end']-s['trimmed_start']:.2f}s)")

# Resize each subclipped to vertical 1080x1920
# Source is 1920x1080 (16:9), target is 1080x1920 (9:16)
# Approach: resized to cover height 1920, then center-crop width to 1080
print("\nResizing and cropping to vertical 1080x1920...")

processed_clips = []
for i, sub in enumerate(subclippeds):
    # Resize height to 1920, width scales proportionally
    # 1920x1080 -> height=1920, width = 1920 * 1920/1080
    resizedd = sub.resized(height=1920)
    w, h = resizedd.size
    print(f"Clip {i}: after resized height=1920, width={w:.1f}")

    # Center-crop width to 1080
    x1 = (w - 1080) / 2
    x2 = x1 + 1080
    # Crop
    cropped = resizedd.cropped(x1=x1, y1=0, x2=x2, y2=1920)

    processed_clips.append(cropped)
    print(f"Clip {i}: cropped to 1080x1920")

# Concatenate processed clips with crossfade
print("\nConcatenating clips with crossfade transitions...")
final_clip = mpy.concatenate_videoclips(processed_clips, method="compose")
print(f"Concatenated clip: {final_clip.duration:.2f}s, size={final_clip.size}")

# Add background music - simple ambient sine wave
print("\nAdding background music...")
try:
    dur = final_clip.duration
    # Generate stereo ambient audio
    n_frames = int(dur * 22050)
    # Two channels (stereo)
    amplitude = 0.03  # Very low volume
    t = np.linspace(0, dur, n_frames, endpoint=False)
    # Low frequency sine for ambiance
    freq = 150  # Low bass frequency
    wave_left = np.sin(2 * np.pi * freq * t) * amplitude
    wave_right = np.sin(2 * np.pi * freq * t * 0.85) * amplitude * 0.7
    audio_data = np.column_stack([wave_left, wave_right])

    audio_clip = mpy.AudioArrayClip(audio_data, fps=22050)
    final_clip = final_clip.set_audio(audio_clip)
    print("Background audio added")
except Exception as e:
    print(f"Audio generation note: {type(e).__name__}: {e}")
    print("Exporting without custom audio")

# Export the final vertical reel
print("\n" + "=" * 60)
print("EXPORTING BTS REEL")
print("=" * 60)

try:
    final_clip.write_videofile(
        output_path,
        codec='libx264',
        audio_codec='aac',
        fps=24,
        logger='bar'
    )
    print(f"\n[SUCCESS] BTS reel exported successfully to: {output_path}")
except Exception as e:
    print(f"\n[FAILED] Export failed: {type(e).__name__}: {e}")
    try:
        final_clip.write_videofile(
            output_path,
            codec='libx264',
            audio=False,
            fps=24,
            logger=None
        )
        print(f"[SUCCESS] Video exported (no audio) to: {output_path}")
    except Exception as e2:
        print(f"[FAILED] Alternative export also failed: {type(e2).__name__}: {e2}")

# Clean up - close all clips
print("\nCleaning up clips...")
for clip in subclippeds:
    clip.close()
final_clip.close()
for pc in processed_clips:
    pc.close()
