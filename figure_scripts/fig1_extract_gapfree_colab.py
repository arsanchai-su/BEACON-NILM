import os, re, subprocess, numpy as np, pandas as pd
from google.colab import drive
if not os.path.exists('/content/drive/MyDrive'): drive.mount('/content/drive')
SRC = '/content/drive/MyDrive/refit'; DATA = '/content/refit'; OUT = '/content/drive/MyDrive/fig1_gapfree'
os.makedirs(DATA, exist_ok=True); os.makedirs(OUT, exist_ok=True)
CH = {2: 8, 3: 9, 4: 9, 5: 8}                       # kettle channels (channel_map.csv of the full run)
SP, THR, PMAX, AGG_CLIP = 8, 1500, 3998, 10000
need = [f'CLEAN_House{h}.csv' for h in CH]
if not all(os.path.exists(os.path.join(DATA, f)) for f in need):
    arc = [os.path.join(SRC, f) for f in sorted(os.listdir(SRC)) if f.endswith('.7z') and os.path.getsize(os.path.join(SRC, f)) > 4e8][0]
    print('archive', arc)
    if subprocess.run(['which', '7z'], capture_output=True).returncode != 0:
        subprocess.run(['apt-get', '-qq', 'install', '-y', 'p7zip-full'], check=False)
    subprocess.run(['7z', 'e', '-y', f'-o{DATA}', arc] + need + ['-r'], check=True, stdout=subprocess.DEVNULL)
print(sorted(os.listdir(DATA)))
def load_house(h, channel):                            # identical to the benchmark notebook
    df = pd.read_csv(os.path.join(DATA, f'CLEAN_House{h}.csv'), usecols=['Unix', 'Aggregate', f'Appliance{channel}'])
    df = df.dropna(subset=['Unix']).sort_values('Unix').drop_duplicates('Unix')
    u = df['Unix'].values.astype(np.int64); u0 = u.min(); t = (u - u0) // SP; n = int(t.max()) + 1
    def to_grid(v):
        g = np.full(n, np.nan, dtype=np.float32); g[t] = v.astype(np.float32)
        return pd.Series(g).ffill(limit=3).values.astype(np.float32)
    return to_grid(df['Aggregate'].values), to_grid(df[f'Appliance{channel}'].values), int(u0)
L = int(48 * 3600 / SP); LEAD = int(30 * 60 / SP)
rows, info = [], []
for h, ch in CH.items():
    agg, y, u0 = load_house(h, ch)
    agg = np.clip(agg, 0, AGG_CLIP); y = np.clip(y, 0, PMAX); n = len(agg)
    bad = np.concatenate([[0], np.cumsum(np.isnan(agg) | np.isnan(y))])
    on = np.nan_to_num(y) > THR
    s = np.where(np.diff(on.astype(np.int8)) == 1)[0] + 1 - LEAD
    s = s[(s >= 0) & (s + L <= n)]; s = s[(bad[s + L] - bad[s]) == 0]
    st = int(s[np.argmin(np.abs(s - n / 2))]); seg = slice(st, st + L)
    t0 = pd.to_datetime(u0 + st * SP, unit='s', utc=True).tz_convert('Europe/London')
    na = int(np.sum(np.diff(on[seg].astype(np.int8)) == 1))
    info.append(dict(house=h, start=str(t0), activations=na, candidates=len(s)))
    print(f'house {h}: start {t0:%Y-%m-%d %H:%M}, {na} activations, gap-free ({len(s)} candidate periods)')
    rows.append(pd.DataFrame(dict(house=h, i=np.arange(L), aggregate_W=np.round(agg[seg]).astype(int),
                                  kettle_W=np.round(y[seg]).astype(int), t_h=np.arange(L) * SP / 3600)))
pd.concat(rows).to_csv(os.path.join(OUT, 'fig1_signals_data.csv'), index=False)
pd.DataFrame(info).to_csv(os.path.join(OUT, 'fig1_signals_info.csv'), index=False)
print('saved to', OUT, '| DONE_FIG1')
