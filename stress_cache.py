import sys, tempfile, threading, time
from gpt_researcher.utils.research_cache import ResearchCache
root = tempfile.mkdtemp(); key = ("R", "q", None, 5); stop = time.time() + 15
caches = [ResearchCache(root) for _ in range(8)]
caches[0].set_search_results(*key, [{"href": "x"}]); misses = [0] * 8; failed = [0] * 8; ops = [0] * 8
def work(i):
    while time.time() < stop:
        ops[i] += 1
        if i % 2: failed[i] += caches[i].set_search_results(*key, [{"href": str(i)}]) is False
        else: misses[i] += caches[i].get_search_results(*key) is None
ts = [threading.Thread(target=work, args=(i,)) for i in range(8)]
[t.start() for t in ts]; [t.join() for t in ts]
print(sys.argv[1], "ops", sum(ops), "failed writes", sum(failed), "failed reads", sum(misses))
