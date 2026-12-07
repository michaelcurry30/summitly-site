#!/usr/bin/env python3
"""ZEVRA viral editor: turns 1-3 Flow clips into a punchy vertical short.

python3 studio/zvfx/viral.py spec.json

spec = {
  "out": "media/zevra/zv_X_ig.mp4",          # output (an _yt twin is made if "end_yt" is given)
  "clips": [{"path": "...mp4", "in": 0.4, "out": 7.9}, ...],
  "lines": [{"clip": 0, "text": "Bro, those shoes look homemade."}, ...],   # dialogue as written (forced-aligned offline)
  "words": [[clip, t0, t1, "WORD"], ...],      # optional: manual word timings (clip-relative), overrides "lines"
  "hook": "MALL COP JUDGED MY FIT",           # top text 0-2.5 s (no emoji: the font has none)
  "end_ig": "LINK IN BIO ↑", "end_yt": "LINK IN DESCRIPTION ↓",
  "punch": [[clip, t], ...],                  # clip-relative moments for zoom punch + shake + boom (the reveal, the price)
  "accent": ["ZEVRA", "$41"],                 # words drawn in red
  "satisfying": false                         # true: no word captions
}
DEFAULT "seamless": true (Michael 2026-12-06): no hook box, no end text, no flashes/zooms/shakes/bar,
hard-cut join so clips made with Flow Frames-to-Video (clip 2 starts on clip 1's last frame) play as ONE shot.
Only word-by-word captions + a small corner watermark are added. "seamless": false enables the old effects:
slow push-in on every clip, zoom punch + camera shake + bass boom on each punch,
white flash + whoosh on every cut, word-by-word pop captions (accent words red), hook, end text,
corner watermark, thin red progress bar, loudness -14 LUFS. 1080x1920, 30 fps.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "anton.ttf")
W, H = 1080, 1920
FPS = 24  # set from the first clip in main()
RED = "&H001F3BFF"  # #FF3B1F in ASS BGR


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def dur(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def align(clip, text, t_in, t_out):
    """Offline forced alignment (pocketsphinx). Returns [(t0, t1, word)] clip-relative; falls back to even spread."""
    words = text.split()
    raw = tempfile.mktemp(suffix=".raw")
    sh(["ffmpeg", "-v", "error", "-y", "-ss", str(t_in), "-to", str(t_out), "-i", clip, "-ar", "16000", "-ac", "1", "-f", "s16le", raw])
    out = []
    try:
        from pocketsphinx import Decoder
        d = Decoder(samprate=16000)
        spoken = " ".join(n for n in (norm(w) for w in words) if n)
        d.set_align_text(spoken.replace("zevra", "zebra"))
        d.start_utt(); d.process_raw(open(raw, "rb").read(), full_utt=True); d.end_utt()
        segs = [s for s in d.seg() if s.word not in ("<s>", "</s>", "<sil>", "[NOISE]")]
        if len(segs) == len([w for w in words if norm(w)]):
            ws = [w for w in words if norm(w)]
            out = [(t_in + s.start_frame / 100, t_in + (s.end_frame + 1) / 100, ws[i]) for i, s in enumerate(segs)]
    except Exception as e:
        print("align fallback:", e, file=sys.stderr)
    if not out:  # spread over detected speech
        span = (t_in + 0.2, t_out - 0.3)
        n = max(1, len(words)); step = (span[1] - span[0]) / n
        out = [(span[0] + i * step, span[0] + (i + 1) * step, w) for i, w in enumerate(words)]
    os.remove(raw)
    return out


def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_ass(words, hook, end, total, accent):
    acc = {norm(a) for a in accent}
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Word,Anton,118,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,7,4,5,40,40,0,1
Style: Hook,Anton,92,&H00FFFFFF,&H00FFFFFF,&H001F3BFF,&H001F3BFF,0,0,0,0,100,100,1,0,3,14,0,8,70,70,300,1
Style: End,Anton,88,&H00FFFFFF,&H00FFFFFF,&H001F3BFF,&H001F3BFF,0,0,0,0,100,100,1,0,3,14,0,8,70,70,300,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    pos = f"\\pos({W // 2},{int(H * 0.60)})"
    ws = sorted(words)
    for i, (t0, t1, w) in enumerate(ws):
        nxt = ws[i + 1][0] if i + 1 < len(ws) else t1 + 0.4
        t1 = nxt if nxt - t1 < 0.18 else t1 + 0.08
        col = f"\\c{RED}" if norm(w) in acc or w.startswith("$") else ""
        ev.append(f"Dialogue: 1,{ass_time(t0)},{ass_time(t1)},Word,,0,0,0,,{{{pos}{col}\\fscx135\\fscy135\\t(0,90,\\fscx100\\fscy100)}}{w.upper()}")
    if hook:
        ev.append(f"Dialogue: 2,{ass_time(0)},{ass_time(2.5)},Hook,,0,0,0,,{{\\fad(0,200)}}{hook.upper()}")
    if end:
        ev.append(f"Dialogue: 2,{ass_time(total - 2.0)},{ass_time(total)},End,,0,0,0,,{{\\fad(150,0)\\fscx120\\fscy120\\t(0,120,\\fscx100\\fscy100)}}{end.upper()}")
    return head + "\n".join(ev) + "\n"


def main(spec_path):
    sp = json.load(open(spec_path))
    clips = sp["clips"]
    global FPS
    r = sh(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=r_frame_rate","-of","csv=p=0",clips[0]["path"]]).stdout.strip().split("/")
    FPS = sp.get("fps") or round(int(r[0]) / int(r[1] or 1))
    seam = sp.get("seamless", True)
    XF = 0.0 if seam else 0.15
    for c in clips:
        c.setdefault("in", 0.0)
        c.setdefault("out", dur(c["path"]) - 0.05)
    lens = [c["out"] - c["in"] for c in clips]
    starts, acc = [], 0.0
    for i, L in enumerate(lens):
        starts.append(acc); acc += L - (XF if i < len(lens) - 1 else 0)
    total = acc

    # words on the joined timeline
    words = []
    if not sp.get("satisfying"):
        if sp.get("words"):
            for ci, t0, t1, w in sp["words"]:
                words.append((starts[ci] + t0 - clips[ci]["in"], starts[ci] + t1 - clips[ci]["in"], w))
        else:
            for ln in sp.get("lines", []):
                c = clips[ln["clip"]]
                for t0, t1, w in align(c["path"], ln["text"], c["in"], c["out"]):
                    words.append((starts[ln["clip"]] + t0 - c["in"], starts[ln["clip"]] + t1 - c["in"], w))
    punches = [starts[ci] + t - clips[ci]["in"] for ci, t in sp.get("punch", [])]

    tmp = tempfile.mkdtemp()
    # --- video: per-clip push-in, join with white flash
    fc, inputs = [], []
    for i, c in enumerate(clips):
        inputs += ["-ss", str(c["in"]), "-to", str(c["out"]), "-i", c["path"]]
        L = lens[i]
        fc.append(f"[{i}:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[c{i}]")
    prev = "c0"
    if seam and len(clips) > 1:
        fc.append("".join(f"[c{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=1:a=0[j]"); prev = "j"
    else:
        for i in range(1, len(clips)):
            off = round(starts[i], 3)
            fc.append(f"[{prev}][c{i}]xfade=transition=fadewhite:duration={XF}:offset={off}[j{i}]")
            prev = f"j{i}"
    # zoom: slow push-in + decaying punch; shake on punch
    z = "(1" if seam else f"(1+0.06*t/{total:.3f}"
    if seam: punches = []
    shx, shy = "0", "0"
    for p in punches:
        z += f"+if(gte(t,{p:.3f}),0.16*exp(-(t-{p:.3f})*5),0)"
        shx += f"+if(gte(t,{p:.3f}),14*sin((t-{p:.3f})*95)*exp(-(t-{p:.3f})*7),0)"
        shy += f"+if(gte(t,{p:.3f}),10*cos((t-{p:.3f})*80)*exp(-(t-{p:.3f})*7),0)"
    z += ")"
    fc.append(f"[{prev}]scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame:flags=bicubic,"
              f"crop={W}:{H}:x='(iw-{W})/2+({shx})':y='(ih-{H})/2+({shy})'[zv]")
    # captions + text
    ass_ig = os.path.join(tmp, "ig.ass")
    open(ass_ig, "w").write(build_ass(words, sp.get("hook"), sp.get("end_ig"), total, sp.get("accent", ["ZEVRA"])))
    wm = "drawtext=fontfile=%s:text='zevraathletics.store':fontsize=34:fontcolor=white@0.55:x=w-text_w-36:y=h-text_h-70" % FONT
    bar = ("[base]null[v]" if seam else f"color=c=0xFF3B1F:s={W}x10:r={FPS}:d={total:.3f}[pb];[base][pb]overlay=x='-{W}+{W}*t/{total:.3f}':y={H}-10:shortest=1[v]")

    # --- audio: clip audio joined + whoosh on cuts + boom on punches
    afc = []
    for i in range(len(clips)):
        afc.append(f"[{i}:a]aresample=48000,asetpts=PTS-STARTPTS[a{i}]")
    pa = "a0"
    if seam and len(clips) > 1:
        afc.append("".join(f"[a{i}]" for i in range(len(clips))) + f"concat=n={len(clips)}:v=0:a=1[aj]"); pa = "aj"
    else:
        for i in range(1, len(clips)):
            afc.append(f"[{pa}][a{i}]acrossfade=d={XF}[aj{i}]"); pa = f"aj{i}"
    sfx, k = [], 0
    for i in (range(1, len(clips)) if not seam else []):
        d = int(max(0, starts[i] - 0.18) * 1000)
        afc.append(f"anoisesrc=d=0.45:c=pink:a=0.9:r=48000,highpass=f=600,lowpass=f=6000,afade=t=in:d=0.25,afade=t=out:st=0.25:d=0.2,volume=0.55,adelay={d}|{d}[s{k}]")
        sfx.append(f"[s{k}]"); k += 1
    for p in punches:
        d = int(p * 1000)
        afc.append(f"sine=f=52:d=0.7:r=48000,volume=1.6,afade=t=out:st=0.05:d=0.65:curve=exp,adelay={d}|{d}[s{k}]")
        sfx.append(f"[s{k}]"); k += 1
    if sfx:
        afc.append(f"[{pa}]{''.join(sfx)}amix=inputs={1 + len(sfx)}:normalize=0:duration=first[am]"); pa = "am"
    afc.append(f"[{pa}]loudnorm=I=-14:TP=-1.5[a]")

    def render(out, ass):
        g = ";".join(fc + [f"[zv]ass={ass}:fontsdir={HERE},{wm}[base]", bar] + afc)
        sh(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", g, "-map", "[v]", "-map", "[a]",
            "-t", f"{total:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out + ".part.mp4"])
        os.replace(out + ".part.mp4", out)
        print(out, f"{total:.2f}s")

    render(sp["out"], ass_ig)
    if sp.get("end_yt"):
        ass_yt = os.path.join(tmp, "yt.ass")
        open(ass_yt, "w").write(build_ass(words, sp.get("hook"), sp["end_yt"], total, sp.get("accent", ["ZEVRA"])))
        render(re.sub(r"_ig\.mp4$", "_yt.mp4", sp["out"]) if sp["out"].endswith("_ig.mp4") else sp["out"].replace(".mp4", "_yt.mp4"), ass_yt)
    json.dump({"words": words, "punches": punches, "total": total}, open(sp["out"] + ".json", "w"))


if __name__ == "__main__":
    main(sys.argv[1])
