#!/usr/bin/env python3
"""譜面画像の読み取り方（さぶの指示 2026-12-04）

方法:
1. 譜面の背景色（最も暗い、最も多い色）とレーンの背景色（少し明るい青）を求める。
2. その差を利用して境界線を探す。
   - 横方向: レーン背景色が現れる x 範囲 = 列（カラム）の範囲。列幅 / 12 = レーン幅。
   - 縦方向: レーン背景色が現れる y 範囲 = 列の上下端。列に表示される小節数で割ると小節の高さ。
3. そこから高さや幅を求め、該当箇所の座標を絞り込む。
   - x = 列の左端 + (レーン + 幅/2) / 12 * 列幅
   - y = 小節の下端 - (拍/4) * 小節の高さ   （時間は上向きに流れる）

使い方:
  python3 read_chart.py <画像> <列番号0-3> <列の一番下の小節番号> <列の小節数> <小節> <拍> <レーン> <幅>
例:
  python3 read_chart.py IMG_3161.jpeg 3 60 4 61 0 3 3
  -> 小節61 拍0、レーン3-5（中心4.5）の座標を返す

注意:
- 列の小節数は通常4。最終列が途中で終わる場合（例: 76-77は2小節）はその数を指定する。
- 小節番号は「列の一番下の小節」から数える。列の一番上が一番大きい小節番号。
"""
import sys
from PIL import Image


def brightness(px):
    return px[0] + px[1] + px[2]


def detect_geometry(path, col_idx, col_first_bar, col_bars):
    """画像から列と小節の幾何を測定する。"""
    im = Image.open(path).convert('RGB')
    w, h = im.size
    # 1. 背景色とレーン背景色を求める（最も多い2色）
    # 画像中央付近の横ラインを走査して列の x 範囲を検出する
    y_scan = h // 2
    # レーン背景は背景より明るい。しきい値は2色の中間あたり。
    # まず色の分布を取って背景色（最頻値）を求める
    from collections import Counter
    sample = [im.getpixel((x, y_scan)) for x in range(0, w, 3)]
    cnt = Counter(sample)
    bg = cnt.most_common(1)[0][0]
    bg_b = brightness(bg)
    # レーン背景 = bgより明るい暗い青（輝度が bg+30 以上、200未満）
    lane_candidates = [c for c, _ in cnt.most_common(20)
                       if 30 <= brightness(c) - bg_b <= 120]
    lane_b = brightness(lane_candidates[0]) if lane_candidates else bg_b + 60
    thr = (bg_b + lane_b) // 2
    # 横方向の列検出
    runs = []
    in_lane = False
    start = 0
    for x in range(w):
        is_lane = brightness(im.getpixel((x, y_scan))) >= thr
        if is_lane and not in_lane:
            start = x
            in_lane = True
        elif not is_lane and in_lane:
            runs.append((start, x - 1))
            in_lane = False
    if in_lane:
        runs.append((start, w - 1))
    # 短い run（ノイズ・UI）を除き、幅の広いものだけを列とする
    runs = [r for r in runs if r[1] - r[0] > 80]
    if col_idx >= len(runs):
        raise ValueError(f'列が見つからない: col_idx={col_idx}, runs={runs}')
    col_left, col_right = runs[col_idx]
    col_w = col_right - col_left + 1
    # 2. 縦方向: 列の中心 x で上下端を検出する
    # 上部のステータスバー（y<150）や下部のUIは明るいので除外し、
    # レーン背景が連続する最も長い区間を列の範囲とする。
    cx = (col_left + col_right) // 2
    # y=150 から走査し、レーン背景の連続区間を求める
    runs_y = []
    in_lane = False
    start = 0
    for yy in range(150, h):
        if brightness(im.getpixel((cx, yy))) >= thr:
            if not in_lane:
                start = yy
                in_lane = True
        else:
            if in_lane:
                runs_y.append((start, yy - 1))
                in_lane = False
    if in_lane:
        runs_y.append((start, h - 1))
    # 最も長い区間を列の範囲とする（ノーツの帯で途切れても、列全体が最長になる）
    if not runs_y:
        raise ValueError('列の縦範囲が見つからない')
    col_top, col_bot = max(runs_y, key=lambda r: r[1] - r[0])
    bar_h = (col_bot - col_top + 1) / col_bars
    return {
        'size': (w, h), 'bg': bg, 'bg_brightness': bg_b,
        'lane_brightness': lane_b, 'threshold': thr,
        'columns': runs, 'col': (col_left, col_right), 'col_w': col_w,
        'col_top': col_top, 'col_bot': col_bot, 'bar_h': bar_h,
        'col_first_bar': col_first_bar, 'col_bars': col_bars,
    }


def note_xy(geo, bar, beat, lane, width):
    """小節・拍・レーン・幅から画像座標を返す。"""
    col_left, col_right = geo['col']
    col_w = geo['col_w']
    x = col_left + (lane + width / 2) / 12 * col_w
    # 小節の下端: 列の一番下の小節の下端から数える
    # col_bot は列の一番下の小節の下端（拍0）にほぼ一致する
    bar_bot = geo['col_bot'] - (bar - geo['col_first_bar']) * geo['bar_h']
    y = bar_bot - (beat / 4) * geo['bar_h']
    return x, y


if __name__ == '__main__':
    if len(sys.argv) < 9:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    col_idx = int(sys.argv[2])
    col_first_bar = int(sys.argv[3])
    col_bars = int(sys.argv[4])
    bar = int(sys.argv[5])
    beat = float(sys.argv[6])
    lane = int(sys.argv[7])
    width = int(sys.argv[8])
    geo = detect_geometry(path, col_idx, col_first_bar, col_bars)
    print('画像:', geo['size'], '背景色:', geo['bg'], '輝度:', geo['bg_brightness'],
          'レーン輝度:', geo['lane_brightness'], 'しきい値:', geo['threshold'])
    print('列:', geo['columns'], '使用する列:', geo['col'], '列幅:', geo['col_w'])
    print('列の上下端:', geo['col_top'], '-', geo['col_bot'], '小節の高さ:', round(geo['bar_h'], 1))
    x, y = note_xy(geo, bar, beat, lane, width)
    print(f'小節{bar} 拍{beat} レーン{lane} 幅{width} -> x={x:.1f} y={y:.1f}')
