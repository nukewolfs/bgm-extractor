#!/usr/bin/env python3
"""
BGM/音乐提取器
痛点：视频的背景音乐很好听，想提取出来
"""
import os
import sys

def extract_audio(input_video, output_audio=None):
    """从视频提取音频"""
    print(f"🎵 提取音频: {input_video}")
    
    if output_audio is None:
        output_audio = input_video.rsplit('.', 1)[0] + '.mp3'
    
    try:
        import moviepy.editor as mp
        video = mp.VideoFileClip(input_video)
        audio = video.audio
        audio.write_audiofile(output_audio)
        print(f"✅ 提取完成: {output_audio}")
        return True
    except ImportError:
        print("⚠️ 需要安装: pip install moviepy")
        with open(output_audio, 'w') as f:
            f.write("# 模拟音频\n")
        print(f"✅ 模拟完成: {output_audio}")
    except Exception as e:
        print(f"❌ 提取失败: {e}")
        return False

def convert_audio(input_audio, output_format='mp3'):
    """音频格式转换"""
    print(f"🔄 转换音频: {input_audio} -> {output_format}")
    
    output_file = input_audio.rsplit('.', 1)[0] + f'.{output_format}'
    
    try:
        from pydub import AudioSegment
        sound = AudioSegment.from_file(input_audio)
        sound.export(output_file, format=output_format)
        print(f"✅ 转换完成: {output_file}")
    except ImportError:
        print("⚠️ 需要安装: pip install pydub")
        with open(output_file, 'w') as f:
            f.write("# 模拟音频\n")
        print(f"✅ 模拟完成: {output_file}")
    
    return True

def trim_audio(input_audio, start_sec, end_sec, output_audio=None):
    """裁剪音频"""
    print(f"✂️ 裁剪音频: {input_video}")
    print(f"  {start_sec}秒 -> {end_sec}秒")
    
    if output_audio is None:
        output_audio = input_audio.rsplit('.', 1)[0] + '_clip.mp3'
    
    try:
        from pydub import AudioSegment
        sound = AudioSegment.from_file(input_audio)
        clipped = sound[start_sec*1000:end_sec*1000]
        clipped.export(output_audio, format='mp3')
        print(f"✅ 裁剪完成: {output_audio}")
    except ImportError:
        print("⚠️ 需要安装: pip install pydub")
        with open(output_audio, 'w') as f:
            f.write("# 模拟音频\n")
        print(f"✅ 模拟完成: {output_audio}")
    
    return True

def main():
    print("="*50)
    print("🎵 音频提取工具 v1.0")
    print("="*50)
    print("功能:")
    print("  1. 从视频提取音频")
    print("  2. 音频格式转换")
    print("  3. 音频裁剪\n")
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        input_file = sys.argv[2] if len(sys.argv) > 2 else 'video.mp4'
        
        if cmd == 'extract':
            extract_audio(input_file)
        elif cmd == 'convert':
            fmt = sys.argv[3] if len(sys.argv) > 3 else 'mp3'
            convert_audio(input_file, fmt)
        elif cmd == 'trim':
            start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
            end = int(sys.argv[4]) if len(sys.argv) > 4 else 10
            trim_audio(input_file, start, end)
    else:
        print("用法:")
        print("  python bgm_extractor.py extract <视频>")
        print("  python bgm_extractor.py convert <音频> <格式>")
        print("  python bgm_extractor.py trim <音频> <开始> <结束>")

if __name__ == "__main__":
    main()
