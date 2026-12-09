# Problem: True if any number repeats in the array, else False.
# Why fast: one loop + set lookup is instant, so O(n) total.


def has_duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False


if __name__ == "__main__":
    assert has_duplicate([1, 2, 3, 3]) is True
    assert has_duplicate([1, 2, 3, 4]) is False
    assert has_duplicate([]) is False
    print("all passed")
