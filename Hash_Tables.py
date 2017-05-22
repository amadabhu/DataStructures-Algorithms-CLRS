#implement a hash table with separate chaining: each bucket holds a
#list of (key, value) pairs; collisions are resolved by appending to
#the bucket's list.


class HashTable:

    def __init__(self, size: int = 16):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _bucket(self, key):
        return self.buckets[hash(key) % self.size]

    def set(self, key, value) -> None:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key, default=None):
        for k, v in self._bucket(key):
            if k == key:
                return v
        return default

    def delete(self, key) -> bool:
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return True
        return False


if __name__ == "__main__":
    h = HashTable()
    h.set("apple", 1)
    h.set("banana", 2)
    h.set("apple", 11)  # update path
    print("get apple   :", h.get("apple"))
    print("get pear    :", h.get("pear", "missing"))
    print("delete apple:", h.delete("apple"))
    print("get apple   :", h.get("apple", "gone"))
