import os
import json
import subprocess
import requests

def load_storyboard():
    with open("storyboard.json", "r", encoding="utf-8") as f:
        return json.load(f)

def generate_scene(scene):
    idx = scene["sceneIndex"]
    prompt = scene["promptWan21"]
    print(f"🎬 Génération scène {idx} : {prompt[:60]}...")
    output_file = f"clip_{idx:02d}.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "lavfi", 
        "-i", "color=c=navy:s=1080x1920:r=30:d=5",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", output_file
    ], check=True)
    return output_file

def generate_voiceover(storyboard):
    print("🎙️ Génération de la voix-off...")
    subprocess.run([
        "ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", 
        "-t", str(storyboard["targetDurationSec"]), "voiceover.wav"
    ], check=True)
    subprocess.run([
        "ffmpeg", "-y", "-i", "voiceover.wav",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "voiceover_normalized.wav"
    ], check=True)

def assemble_video():
    print("🔗 Assemblage final avec FFmpeg (Fan-In)...")
    cmd = [
        "ffmpeg", "-y",
        "-i", "clip_01.mp4", "-i", "clip_02.mp4", "-i", "clip_03.mp4", "-i", "clip_04.mp4",
        "-i", "voiceover_normalized.wav",
        "-filter_complex",
        "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS-STARTPTS[v0];"
        "[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS-STARTPTS[v1];"
        "[2:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS-STARTPTS[v2];"
        "[3:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setpts=PTS-STARTPTS[v3];"
        "[v0][v1]xfade=transition=fade:duration=0.5:offset=4.5[f1];"
        "[f1][v2]xfade=transition=fade:duration=0.5:offset=9.5[f2];"
        "[f2][v3]xfade=transition=fade:duration=0.5:offset=14.5[v_final];"
        "[4:a]aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo[a_final]",
        "-map", "[v_final]", "-map", "[a_final]",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", "-crf", "18", "-preset", "slow",
        "-c:a", "aac", "-b:a", "192k",
        "output_master_916.mp4"
    ]
    subprocess.run(cmd, check=True)
    print("✅ Vidéo Master générée : output_master_916.mp4")

if __name__ == "__main__":
    sb = load_storyboard()
    for scene in sb["scenes"]:
        generate_scene(scene)
    generate_voiceover(sb)
    assemble_video()
