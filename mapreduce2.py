import multiprocessing as mp
import os
num_reducer = 4

Documents = [
    "i am jui",
    "my name is jui",
    "my mother call me jui",
    "my husband call me jui",
]

def map_task(doc_id, text):
    pairs = []
    for word in text.split():
        pairs.append((word, 1))
    return pairs

def shuffle(all_mapped_pairs, num_reducer):
    groups = {}
    for pairs in all_mapped_pairs:
        for word, count in pairs:
            groups.setdefault(word, []).append(count)

    buckets = [{} for _ in range(num_reducer)]

    for words, counts in groups.items():
        bucket_id = hash(words)%num_reducer
        buckets[bucket_id][words]=counts
    return buckets

def reduce_task(bucket_id, bucket):
    result = {}
    for word, counts in bucket.items():
        result[word] = sum(counts)
    return result

def main():
    with mp.Pool(processes = 4) as pool:
        map_results = pool.starmap(map_task, [(i, doc) for i, doc in enumerate(Documents)])

    buckets = shuffle(map_results, num_reducer)

    with mp.Pool(processes = num_reducer) as pool:
        reduce_results = pool.starmap(reduce_task, list(enumerate(buckets)))

    final_counts = {}
    for i in reduce_results:
        final_counts.update(i)
    for word, count in sorted(final_counts.items(), key = lambda kv:-kv[1]):
        print(f"{word:12s} {count}")

if __name__ == "__main__":
    main()