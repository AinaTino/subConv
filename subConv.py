from pathlib import Path as path
import re
from sys import argv

def convert_lrc_to_srt(lrc_file, srt_file):
    with open(lrc_file, 'r', encoding='utf-8') as lrc:
        lines = lrc.readlines()

    srt_lines = []
    index = 1
    length = len(lines)

    for i,line in enumerate(lines):
        # Match the time and lyrics in the lrc file
        match = re.match(r'\[(\d+):(\d+\.\d+)\](.*)', line)
        if match:
            minutes = int(match.group(1))
            seconds = float(match.group(2))
            lyrics = match.group(3).strip()
         # Convert time to SRT format (00:00:00,000)
            total_seconds = minutes * 60 + int(seconds)
            milliseconds = int((seconds - int(seconds)) * 1000)


        if i == (length-1):
            total_seconds = minutes * 60 + int(seconds)
            n_minutes = int(total_seconds // 60)
            n_seconds = int(total_seconds % 60) + 5
            n_milliseconds = 100
        else:
            n_match = re.match(r'\[(\d+):(\d+\.\d+)\](.*)', lines[i+1])
            if n_match:
                n_minutes = int(n_match.group(1))
                n_seconds = float(n_match.group(2))
                if int(n_seconds) - seconds > 5 :
                    n_seconds = seconds + 5

                n_milliseconds = int((n_seconds - int(n_seconds)) * 1000)
                if n_milliseconds <= 200:
                    n_milliseconds = 000
                else:
                    n_milliseconds -= 200

        start_time = f"00:{minutes:02}:{int(seconds):02},{milliseconds:03}"
        end_time = f"00:{n_minutes:02}:{int(n_seconds):02},{n_milliseconds:03}"

        # Add the SRT index, time range, and lyrics
        srt_lines.append(f"{index}\n{start_time} --> {end_time}\n{lyrics}\n\n")
        index += 1

    # Write to the srt file
    with open(srt_file, 'w', encoding='utf-8') as srt:
        srt.writelines(srt_lines)

for a in argv[1::]:
    try:
        convert_lrc_to_srt(a, path(a).stem+'.srt')
    except Exception as e:
        print(f"Erreur: {e}")
    else:
        print(f"Success: {a} --> {path(a).stem+'.srt'}")