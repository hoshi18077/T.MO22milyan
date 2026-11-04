# 14 вариант
def candies_per_bag(candies, bags):
    if bags <= 0:
        return "на 0 делить нельзя"
    return candies/bags

assert candies_per_bag(10, 2) == 5
assert candies_per_bag(5, 0) == "на 0 делить нельзя"
assert candies_per_bag(0,10) == 0

words = ["мир", "страна", "континент"]
sorted_words = sorted(words, key=lambda word: len(word))
print(sorted_words)