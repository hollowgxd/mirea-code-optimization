"""Запуск: python bench.py original ; python bench.py optimized."""
import cProfile, io, json, pstats, random, statistics, sys, timeit
from pathlib import Path
from importlib import import_module

from line_profiler import LineProfiler

out = Path("results")
out.mkdir(exist_ok=True)
name = sys.argv[1]
m = import_module(name)
rows = []
for n in (40, 80, 120, 160, 240, 320):
    def task():
        random.seed(42)
        return m.run_task(n)
    ref = task()
    # Амортизируем накладные расходы таймера. Сравниваем время одной задачи.
    number = 1 if name == 'original' else 100
    samples = [v / number for v in timeit.repeat(task, number=number, repeat=5)]
    rows.append(dict(n=n, result=ref, seconds=statistics.median(samples), samples=samples))
    print(n, ref, rows[-1]['seconds'], flush=True)
(out / f'{name}.json').write_text(json.dumps(rows, indent=2))
random.seed(42)
prof = cProfile.Profile()
prof.runcall(m.run_task, 160)
with (out / f'{name}-cprofile.txt').open('w') as stream:
    pstats.Stats(prof, stream=stream).strip_dirs().sort_stats('tottime').print_stats(12)
lp = LineProfiler(m.count_substrings, m.unique_intersection)
random.seed(42)
lp.runcall(m.run_task, 120)
with (out / f'{name}-lines.txt').open('w') as stream:
    lp.print_stats(stream=stream, output_unit=1e-6)

