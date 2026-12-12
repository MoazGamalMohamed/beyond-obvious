"""Cover still for a motivational song: the song's first picture (as frame 0) + the title card, no lyrics.
Used when the vocal starts at 0 s (title_mode "end"), so frame 0 carries a lyric and not the title.
usage: python3 song_cover.py <film.json> <song.m4a> <words.json> <out.jpg> [t_bg=0] [shade=0.55]"""
import sys, os, json
MT = "/mnt/project-files/studio/micro_tests"
sys.path.insert(0, MT); os.chdir(MT)
import numpy as np, cv2, soundfile as sf
import iz_motivational_photo as M
film, audio, words, out = sys.argv[1:5]
t_bg = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
shade = float(sys.argv[6]) if len(sys.argv) > 6 else 0.55
M.FILM = json.load(open(film))
sig, _ = sf.read(M.to_wav(audio), dtype="float32"); M.DUR = len(sig) / M.SR
M.LINES = M.load_lines(words, M.FILM["line_word_counts"], set(M.FILM.get("chorus_lines", [])))
M.SHOTS = M.build_shots(M.FILM)
bgr = M._finish(M.frame_bgr(t_bg))
surf = M.cairo.ImageSurface(M.cairo.FORMAT_ARGB32, M.W, M.H)
buf = np.frombuffer(surf.get_data(), np.uint8).reshape(M.H, surf.get_stride() // 4, 4)
buf[:, :M.W, :3] = bgr; buf[:, :M.W, 3] = 255; surf.mark_dirty()
ctx = M.cairo.Context(surf)
M.motes(ctx, t_bg)
title = M.FILM["title"]; y = M.FILM.get("word_y", 600)
M.D.font(ctx, 108); w = M.D.text_w(ctx, title); size = 108 if w < 940 else int(108 * 940 / w)
rg = M.cairo.RadialGradient(M.W / 2, y, 40, M.W / 2, y, 700)
rg.add_color_stop_rgba(0, 0, 0, 0, shade); rg.add_color_stop_rgba(1, 0, 0, 0, 0)
ctx.rectangle(0, 0, M.W, M.H); ctx.set_source(rg); ctx.fill()
M.D.text(ctx, title, M.W / 2, y, size, M.GOLD, M.INK, sw=size * 0.12, alpha=1.0)
ctx.move_to(M.W / 2 - 220, y + 70); ctx.line_to(M.W / 2 + 220, y + 70)
ctx.set_source_rgba(*M.GOLD, 0.8); ctx.set_line_width(4); ctx.stroke()
M.IZ.iz_tag(ctx); surf.flush()
img = np.ascontiguousarray(buf[:, :M.W, :3])
cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 92]); print("cover ->", out)
