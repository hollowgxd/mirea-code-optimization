"""Каждый опыт RSS выполняется в новом процессе, отдельно от tracemalloc."""
import gc, json, random, statistics, subprocess, sys, time, timeit, tracemalloc
from pathlib import Path
from importlib import import_module
from memory_profiler import memory_usage

name = sys.argv[1]
m = import_module(name)
out = Path('results')
out.mkdir(exist_ok=True)

def task():
    random.seed(42)
    return m.run_task(n)

if len(sys.argv) > 2:
    n = int(sys.argv[2])
    if sys.argv[3] == 'rss':
        gc.collect()
        samples, value = memory_usage((task, (), {}), interval=.001, retval=True,
                                      max_iterations=1, backend="psutil")
        print(json.dumps([samples[0], max(samples), samples[-1], value]))
    elif sys.argv[3] == 'trace':
        gc.collect()
        tracemalloc.start()
        value = task()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        print(json.dumps([current, peak, value]))
    elif sys.argv[3] == 'lines':
        # Снимок до уничтожения локальных переменных. Этот прогон не идёт в таблицу пика.
        def record(frame, event, arg):
            if frame.f_code == m.build_and_copy.__code__ and event == 'return':
                snap = tracemalloc.take_snapshot()
                for s in snap.statistics('lineno')[:12]:
                    if Path(s.traceback[0].filename).name == name+'.py':
                        print(f'{name}.py:{s.traceback[0].lineno}  {s.size} B  {s.count} blocks')
            return None
        tracemalloc.start()
        sys.setprofile(record)
        task()
        sys.setprofile(None)
    sys.exit()

def child(n, tool):
    return subprocess.check_output([sys.executable, 'bench.py', name, str(n), tool], text=True)
rows = []
for n in (1000, 2500, 5000, 10000, 20000):
    rss0, rss_peak, rss_after, v1 = json.loads(child(n, 'rss'))
    current, peak, v2 = json.loads(child(n, 'trace'))
    assert v1 == v2
    dt = statistics.median(timeit.repeat(task, number=1, repeat=5))
    rows.append(dict(n=n, rss0=rss0, rss_peak=rss_peak, rss_after=rss_after,
                     current=current, peak=peak, result=v1, seconds=dt))
    print(n,peak,dt,flush=True)
(out / f'{name}.json').write_text(json.dumps(rows, indent=2))
(out / f'{name}-lines.txt').write_text(child(5000, 'lines'))

