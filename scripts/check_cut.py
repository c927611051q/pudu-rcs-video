#!/usr/bin/env python3
"""Read-only RCS media check. Python 3.9+ and FFmpeg 6+. No ffprobe or pip modules."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import re
import shutil
import subprocess
import sys

# Expectations are limited to the code-rendered 1080p deliverables. Never infer from names.
PRESETS = {
    'zh': (1762, 'yes', 'h264'), 'en': (1405, 'yes', 'h264'),
    'yield': (240, 'any', ''), 'zh03': (456, 'no', 'prores (HQ)'),
    'zh05': (315, 'no', 'prores (HQ)'),
}
for k, n in enumerate([119, 182, 352, 344, 311, 97], 1):
    PRESETS['en%02d' % k] = (n, 'no', 'prores (HQ)')

def ranges(ids):
    out = []
    for i in ids:
        if out and i == out[-1][1]+1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out

def run(args):
    proc = subprocess.run(['ffmpeg','-nostdin','-hide_banner','-nostats','-xerror']+args,
                          capture_output=True, text=True, errors='replace')
    if proc.returncode:
        raise RuntimeError(proc.stderr[-800:])
    return proc

def audio_packets(path):
    result = run(['-v','error','-copyts','-i',str(path),'-map','0:a:0','-c:a','copy',
                  '-f','framehash','-hash','sha256','-']).stdout
    lines = [line for line in result.splitlines() if line and not line.startswith('#')]
    if not lines:
        raise RuntimeError('Empty audio stream')
    return [l for l in result.splitlines() if l.startswith('#tb ')]+lines

def inspect(opt):
    p = opt.file.resolve(strict=True)
    filters = ('scale=320:180:flags=area,format=yuv420p,showinfo,signalstats,'
               'metadata=mode=print:key=lavfi.signalstats.YDIF')
    log = run(['-i',str(p),'-map','0:v:0','-map','0:a:0?','-vf',filters,
               '-fps_mode','passthrough','-f','null','-']).stderr
    head = log.split('Stream mapping:')[0]
    video = re.search(r'Stream #0:[^\n]*?Video: ([^\n]+)',head)
    tb = re.search(r'config in time_base:\s*(\d+/\d+),\s*frame_rate:\s*(\d+/\d+)',log)
    records = re.findall(r'\bn:\s*(\d+)\s+pts:\s*(-?\d+)\s+pts_time:[^\n]*?mean:\[(\d+)[^\n]*?stdev:\[([\d.]+)',log)
    dif = [float(v) for v in re.findall(r'lavfi.signalstats.YDIF=([0-9.eE+-]+)',log)]
    if not video or not tb or not records or len(records) != len(dif):
        raise RuntimeError('Missing FFmpeg stream, timestamp or signal statistics. Check filters/version.')
    video = video.group(1)
    audio = re.findall(r'Stream #0:[^\n]*?Audio: ([^\n]+)',head)
    rate = Fraction(opt.fps) if opt.fps else (Fraction(30) if opt.preset else Fraction(tb[2]))
    if rate <= 0:
        raise ValueError('Specify a positive --fps.')
    unit = Fraction(tb[1])
    n = len(records)
    gaps, dark, pauses = [], [], []
    start = int(records[0][1])
    prev = start-1
    for i, (index, pts, y, sigma) in enumerate(records):
        t = int(pts)
        # Allow rounding to the nearest native timebase tick, not an entire missing frame.
        if (i != int(index) or t <= prev or
            abs((t-start)*unit-i/rate) > max(unit/2,Fraction(1,1000000))):
            gaps.append(i)
        if float(sigma) < 3 and int(y) < 26:
            dark.append(i)
        if 0 < i < n-1 and dif[i] < .035 and min(dif[i-1],dif[i+1]) > .60:
            pauses.append(i)
        prev = t
    flags = []
    frame_count, expected_audio, codec = PRESETS.get(opt.preset,(None,'any',''))
    size = opt.size or ('1920x1080' if opt.preset else None)
    if opt.frames is not None:
        frame_count = opt.frames
    expected_audio = opt.audio or expected_audio
    if frame_count is not None and n != frame_count:
        flags.append(f'expected {frame_count} frames, found {n}')
    if (expected_audio == 'yes' and not audio) or (expected_audio == 'no' and audio):
        flags.append('audio presence mismatch')
    if size and not re.search(r'\b'+re.escape(size)+r'\b',video):
        flags.append('expected geometry '+size)
    if codec and not video.startswith(codec):
        flags.append('expected codec '+codec)
    if opt.preset and 'bt709' not in video:
        flags.append('missing bt709 stream tag')
    if (opt.preset or opt.fps) and Fraction(tb[2]) != rate:
        flags.append('declared frame rate differs from target')
    if gaps:
        flags.append('nonuniform frame timestamps or discontinuous numbering')
    packet_match = None
    if opt.same_audio_as:
        packet_match = (audio_packets(p) == audio_packets(opt.same_audio_as.resolve(strict=True)))
        if not packet_match:
            flags.append('first audio stream differs in timebase, packet timestamps or data')
    return dict(file=p.name, preset=opt.preset, video=video.strip(), audio=audio,
                declared_fps=tb[2], target_fps=str(rate), frames=n,
                duration_at_target_fps=round(n/float(rate),5), first_pts_seconds=float(start*unit),
                bad_pts_frames=ranges(gaps), same_audio_packets=packet_match, failures=flags,
                review_only_inclusive_frames=dict(
                    dark_flat=ranges(dark), isolated_pause=pauses,
                    low_motion_6_frames=[[a-1,b] for a,b in ranges(i for i in range(1,n) if dif[i]<.035)
                                         if b-a>=4]),
                scope='Frame timing and stream checks only. Inspect flagged ranges, vehicles, UI, overlays and VO manually.')

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('file',type=Path)
    ap.add_argument('--preset',choices=sorted(PRESETS),help='1080p/30 BT.709 code masters only')
    ap.add_argument('--frames',type=int)
    ap.add_argument('--fps',help='e.g. 30 or 30000/1001')
    ap.add_argument('--size',help='e.g. 3840x2160')
    ap.add_argument('--audio',choices=['yes','no','any'])
    ap.add_argument('--same-audio-as',type=Path,help='For untouched stream copies only')
    opt=ap.parse_args()
    if not shutil.which('ffmpeg'):
        ap.error('FFmpeg is required on PATH')
    try:
        result=inspect(opt)
    except (OSError,RuntimeError,ValueError,ZeroDivisionError) as exc:
        print(str(exc),file=sys.stderr)
        return 2
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 1 if result['failures'] else 0

if __name__ == '__main__':
    sys.exit(main())
