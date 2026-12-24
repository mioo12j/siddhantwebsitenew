"""legqueue.py sizes pages [step] : the checker over many pages, three pieces at a time.  sizes e.g. p390,d1440   pages e.g. navy,arm or all"""
import subprocess, sys, os, time, math
from concurrent.futures import ThreadPoolExecutor
U = 'http://localhost:4321/'; P = {'home': 'index.html', 'gale': 'book%201/index.html', 'navy': 'sham-no-varunah/', 'sky': 'the-sky-remembers-their-names/', 'arm': 'between-the-two-armies/', 'contact': 'contact/', 'rw': 'projects/rescueweaver.html', 'lost': '404.html', 'privacy': 'legal/privacy/', 'cookies': 'legal/cookies/', 'terms': 'legal/terms/'}
S = {'p390': (390, 664, 1), 'p360': (360, 640, 1), 'p412': (412, 780, 1), 't820': (820, 1180, 1), 'd1440': (1440, 900, 0), 'd1280': (1280, 720, 0), 'd1920': (1920, 1080, 0), 'u1093': (1093, 550, 0), 'l932': (932, 380, 1)}
H = dict(zip(P, [[55.2, 56.5, 52.3, 47.7, 46.9, 48.4, 46.4], [49.3, 50, 47.8, 45.3, 44.4, 45.3, 44.2], [41.9, 43, 38.6, 29.7, 34, 35.3, 32.6], [47.6, 48.8, 45.7, 42.9, 39.5, 40.4, 39.7], [46.5, 47.4, 45.4, 43.5, 47.4, 47.9, 47], [3.7, 4.4, 3.2, 2.1, 2.2, 2.5, 2], [39.5, 40.1, 38.4, 37.2, 35.3, 35.8, 35.3], [1]*7, [16, 18, 13, 7, 6, 7.5, 5], [8, 9, 7, 4, 4, 5, 3], [13, 15, 11, 6, 5, 6.5, 4.5]]))
for _n,_a,_b in (('home',51.1,58.1),('gale',46.8,50),('navy',40.3,50),('sky',44,49),('arm',49.1,51.4),('contact',3.1,4.3),('rw',38.3,41.5)): H[_n]=list(H[_n])+[_a,_b]
sizes = sys.argv[1].split(','); pages = list(P) if sys.argv[2] == 'all' else sys.argv[2].split(','); st = float(sys.argv[3]) if len(sys.argv) > 3 else .5; mode = sys.argv[4] if len(sys.argv) > 4 else ''
jobs = []
for s in sizes:
    for p in pages:
        n = H[p][list(S).index(s)]; k = max(1, math.ceil(n / ((6 if p in ('gale', 'rw', 'home') else 9) if s[0] in 'dul' else 10) / max(st / .5, 1))); w, h, t = S[s]
        for i in range(k):
            a = round(n / k * i / st) * st; z = round(n / k * (i + 1) / st) * st - st / 2; jobs.append((f'{p}-{s}{mode}-{i}', U + P[p], w, h, t, a, z))
def run(j):
    n, u, w, h, t, a, z = j; r = subprocess.run(['timeout', '170', 'node', 'tools/legible.js', f'shots/leg/{n}.json', u, str(w), str(h), str(t), str(a), str(z), str(st), mode], capture_output=True, text=True); open(f'shots/leg/{n}.log', 'w').write(r.stdout + r.stderr[-400:]); return n
t0 = time.time()
with ThreadPoolExecutor(3) as ex: list(ex.map(run, jobs))
print('done', len(jobs), 'pieces', round(time.time() - t0), 's')
