import numpy as np

## Broadcasting helps us perform operations on arrays with two different sizes

## The dimensions have to be the same size or,
## One of the dimensions has a size of one

#One row, four columns
array1 = np.array([[1, 2, 3, 4]])

#One column, four rows
array2 = np.array([[1], [2], [3], [4]])

##print(array1.shape)
##print(array2.shape)

print(array1 * array2)

## Aggregate functions

array3 = np.array([[1, 2, 3, 4, 5], 
                   [6, 7, 8, 9, 10]])

#print(np.mean(array3))
#print(np.std(array3))
#print(np.var(array3))
#print(np.min(array3))
#print(np.max(array3))

## Gets the index of the min/max of the array
#print(np.argmax(array3))
#print(np.argmin(array3))

## axis 0 prints the columns, 1 prints the rows
print(np.sum(array3, axis=0))

### Filtering

ages = np.array([[17, 19, 21, 40, 82, 45],
                [4, 63, 51, 48, 70, 32]])

teenagers = ages[(ages < 18) & (ages >= 13)]

## Preserves the shape of the orginal age by replacing values with some sort of default value
adults = np.where(ages >= 18, ages, 0)
print(adults)