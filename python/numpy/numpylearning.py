# numpy helps us speed up our code

#Gives an alias for numpy as np (renames it)
import numpy as np


#print(array)

alphabet = np.array(
    [[["a", "b", "c"],["d", "e", "f"],["g", "h", "i"]],
    [ ["j", "k", "l"],["m", "n", "o"],["p", "q", "r"]],
    [["s", "t", "u"],["v", "w", "x"],["y", "z", "_"]]]
)

#Multidimensional indexing, faster than chain indexing
#print(alphabet[0, 0 , 1])

threeLetteredWord = alphabet[0, 0, 2] + alphabet[0, 0, 0] + alphabet[2, 0, 1]

#print(threeLetteredWord)

# start:stop:step
print(alphabet[0, ::-1, 0])

nums = np.array([1.6, 2.2, 3.3, 4.4])

#Lets us multiply arrays by scalars, 
#something that normally doesn't work as intended in python
#print(nums * 2)

##Built in numpy math functions

#print(np.sqrt(nums))
#print(np.floor(nums))
#print(np.round(nums))

##Has constants to!
# print(np.pi)

## Makes arithmetic on elements easier

nums1 = np.array([1, 2, 3])
nums2 = np.array([4, 5, 6])

print(nums1 ** nums2)

## Comparasion operators

scores = np.array([55, 92, 100, 42, 86])

## Outputs a boolean array, not just a boolean
print(scores >= 60)

scores[scores < 60] = 0
print(scores)