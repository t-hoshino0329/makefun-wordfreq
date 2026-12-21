import gc
gc.disable()

import os
# The C helper behind collections.Counter; importing it directly skips the
# ~5 ms cost of importing the whole collections package.
from _collections import _count_elements


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()

    # 256-byte table: letters -> lowercase, everything else -> space.
    table = bytearray(b' ' * 256)
    for c in range(65, 91):
        table[c] = c + 32
        table[c + 32] = c + 32
    words = data.translate(bytes(table)).split()

    counts = {}
    _count_elements(counts, words)

    if len(counts) > 50:
        # 50th-largest count via C timsort over plain ints; avoids the
        # ~1 ms heapq import and heapq.nlargest's Python-level loop.
        threshold = sorted(counts.values())[-50]
        items = [(-c, w) for w, c in counts.items() if c >= threshold]
    else:
        items = [(-c, w) for w, c in counts.items()]
    items.sort()

    out = b''.join(w + b' ' + str(-c).encode() + b'\n' for c, w in items[:50])

    stem = name[:-3] if name.endswith('.in') else name.rsplit('.', 1)[0]
    try:
        os.mkdir('/output')
    except FileExistsError:
        pass
    with open('/output/' + stem + '.out', 'wb') as f:
        f.write(out)


main()
