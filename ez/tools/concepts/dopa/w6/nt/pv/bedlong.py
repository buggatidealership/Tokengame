"""Longer cuts of the prediction film's bed (owner, 2026-12-08: more reading time). w8f-horns is 174 BPM from 0 s, drop 1 on beat 36,
drop 2 on beat 77. Whole bars are copied on that grid, with 10 ms crossfades at the seams:
  w8f-horns-b: 8 bars of the groove (beats 36-68) inserted at beat 68, before drop 2's run-in, so drop 2 lands on beat 109 (letters held longer)
  w8f-horns-c: 4 bars of the groove (beats 52-68) inserted at beat 68, so drop 2 lands on beat 93 (the middle pace, slot 18)
  w8f-horns-a: 8 bars after drop 2 (beats 80-96 twice) inserted at beat 96, so the closing read-all screen has music under it
Usage (from dopa/): /usr/bin/python3 w6/nt/pv/bedlong.py"""
import subprocess, numpy as np
H = '/home/user/Tokengame/ez/tools/concepts/launchvid/hedra/music/'; SR = 48000; B = 60 / 174
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', H + 'w8f-horns.mp3', '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout
m = np.frombuffer(raw, '<i2').reshape(-1, 2).astype(float)
at = lambda b: int(round(b * B * SR)); X = int(.01 * SR)
def join(parts):
    o = parts[0]
    for p in parts[1:]:
        f = np.linspace(1, 0, X)[:, None]; o = np.concatenate([o[:-X], o[-X:] * f + p[:X] * (1 - f), p[X:]])
    return o
def write(o, name):
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-b:a', '256k', H + name + '.mp3'],
                       input=np.clip(o, -32768, 32767).astype('<i2').tobytes()); print(name, round(len(o) / SR, 2), 's')
write(join([m[:at(68) + X], m[at(36):at(68) + X], m[at(68):]]), 'w8f-horns-b')
write(join([m[:at(96) + X], m[at(80):at(96) + X], m[at(80):at(96) + X], m[at(96):]]), 'w8f-horns-a')
write(join([m[:at(68) + X], m[at(52):at(68) + X], m[at(68):]]), 'w8f-horns-c')
