import unittest

from lru_cache import LruCache

class LruCacheTest(unittest.TestCase):
    def test_zero_limit_is_error(self):
        self.assertRaises(ValueError, lambda: LruCache(limit=0))

    def test_set_then_get(self):
        cache = LruCache(limit=10)

        self.assertIsNone(cache.get("greeting"))
        self.assertIsNone(cache.get("parting"))

        cache.set("greeting", "hello")

        self.assertEqual(cache.get("greeting"), "hello")
        self.assertIsNone(cache.get("parting"))

    def test_limit(self):
        limit = 3
        cache = LruCache(limit=limit)

        keys = ["a", "b", "c", "d", "e"]

        for key in keys:
            cache.set(key, f"{key}-1")

        hits = 0
        for key in keys:
            if cache.get(key) is not None:
                hits += 1

        self.assertEqual(hits, limit)

    def test_eviction_order_just_inserts(self):
        cache = LruCache(limit=2)

        cache.set("a", 1)
        cache.set("b", 2)
        cache.set("c", 3)
        self.assertIsNone(cache.get("a"))

    def test_eviction_order_after_gets(self):
        cache = LruCache(limit=2)

        cache.set("a", 1)
        cache.set("b", 2)
        cache.get("a")
        cache.get("b")
        cache.get("a")
        cache.set("c", 3)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("a"), 1)
        self.assertEqual(cache.get("c"), 3)

    def test_negative_limit_is_error(self):
        self.assertRaises(ValueError, lambda: LruCache(limit=-1))

    def test_updating_value_marks_key_as_recently_used(self):
        cache = LruCache(limit=2)
        cache.set("a", 1)
        cache.set("b", 2)

        cache.set("a", 10)
        cache.set("c", 3)

        self.assertEqual(cache.get("a"), 10)
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("c"), 3)

    def test_missing_get_does_not_change_eviction_order(self):
        cache = LruCache(limit=2)
        cache.set("a", 1)
        cache.set("b", 2)

        self.assertIsNone(cache.get("missing"))
        cache.set("c", 3)

        self.assertIsNone(cache.get("a"))
        self.assertEqual(cache.get("b"), 2)
        self.assertEqual(cache.get("c"), 3)


if __name__ == "__main__":
    unittest.main()
