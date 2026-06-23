import random
# Exercise 1A - Fisher Yates Shuffle
# i am using this method because it gives every permutation equal chance.
# i start from last index and swap it with a random index from 0 to i.
# after placing one element at index i, I don't touch that index again.
# this avoids bias and also works in O(n) time with O(1) extra space.
arr=[1,2,3,4,5,6]
n = len(arr)
for i in range(n - 1, 0, -1):
    j = random.randint(0, i)
    arr[i], arr[j] = arr[j], arr[i]

print(arr)
# Exercise 1B -Naive Shuffle Method
# here I swap every index with a random index from whole array.
# this looks like shuffle but it is biased.
# because same element can get swapped many times and some permutations
# can happen more times than other permutations.
for i in range(n):
    j = random.randint(0, n - 1)
    arr[i], arr[j] = arr[j], arr[i]
print(arr)