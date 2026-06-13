"""
Cambridge 9618 — A Level Computer Science
Syllabus reference: 19.1 Abstract Data Types (ADTs)
Topic: Hash Table (open addressing with linear probing)

Description:
    A hash table stores key/value pairs and uses a hash function to
    decide where each key goes, giving near-instant lookups. Here the
    hash function is  key MOD table_size. When two keys map to the same
    slot (a 'collision'), linear probing checks the next slot, wrapping
    around the array, until a free slot is found.

Expected output:
    Key 15 -> slot 1
    Key 22 -> slot 2
    Value for key 22: Karachi
    Value for key 99: None
"""

TABLE_SIZE = 7


class HashTable:
    def __init__(self):
        self.keys = [None] * TABLE_SIZE
        self.values = [None] * TABLE_SIZE

    def _hash(self, key):
        return key % TABLE_SIZE

    def insert(self, key, value):
        slot = self._hash(key)
        # linear probing: move on until we find a free slot
        while self.keys[slot] is not None and self.keys[slot] != key:
            slot = (slot + 1) % TABLE_SIZE
        self.keys[slot] = key
        self.values[slot] = value
        print(f"Key {key} -> slot {slot}")

    def get(self, key):
        slot = self._hash(key)
        start = slot
        while self.keys[slot] is not None:
            if self.keys[slot] == key:
                return self.values[slot]
            slot = (slot + 1) % TABLE_SIZE
            if slot == start:        # came full circle -> not present
                break
        return None


if __name__ == "__main__":
    table = HashTable()
    table.insert(15, "Lahore")     # 15 % 7 = 1
    table.insert(22, "Karachi")    # 22 % 7 = 1 -> collision -> slot 2
    print(f"Value for key 22: {table.get(22)}")
    print(f"Value for key 99: {table.get(99)}")
