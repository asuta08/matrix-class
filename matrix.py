class Matrix:
    def __init__(self, size, values):
        if len(values) != size * size:
            raise ValueError('Number of values must be size * size!')
        self.size = size
        self.values = [[values[i + size * j] for i in range(size)] for j in range(size)]

    def __eq__(self, other):
        if self.values == other.values:
            return True
        return False

    def _apply_operation(self, other, operation):
        if self.size != other.size:
            raise ValueError('Matrix sizes must be equal for this operation!')
        new_values = [operation(self.values[i][j], other.values[i][j])
                      for i in range(self.size) for j in range(self.size)]
        return Matrix(self.size, new_values)

    def __add__(self, other):
        return self._apply_operation(other, lambda a,b: a + b)

    def __sub__(self, other):
        return self._apply_operation(other, lambda a,b: a - b)

    def __mul__(self, other):
        if not isinstance(other, Matrix | int | float):
            raise TypeError('Factors must be Matrix and (Matrix or int or float)!')
        if isinstance(other, int | float):
            new_values = [other * self.values[i][j] for i in range(self.size) for j in range(self.size)]
            return Matrix(self.size, new_values)
        if self.size != other.size:
            raise ValueError('Matrix sizes must be equal for multiplication')
        new_values = []
        for i in range(self.size):
            for j in range(self.size):
                new_value = 0
                for k in range(self.size):
                    new_value += self.values[i][k] * other.values[k][j]
                new_values.append(new_value)
        return Matrix(self.size, new_values)

    def __rmul__(self, other):
        if not isinstance(other, int | float):
            raise TypeError('Can only multiply by int or float!')
        return self.__mul__(other)

    def _get_minor(self, j):
        minor = [row[:j] + row[j + 1:] for row in self.values[1:]]
        values = []
        for row in minor:
            for el in row:
                values.append(el)
        return Matrix(self.size-1, values)

    def _determinant_recursive(self):
        if self.size == 1:
            return self.values[0][0]
        if self.size == 2:
            return self.values[0][0] * self.values[1][1] - self.values[1][0] * self.values[0][1]
        det = 0
        for j in range(self.size):
            minor = self._get_minor(j)
            det += (-1)**j * self.values[0][j] * minor._determinant_recursive()
        return det

    def determinant(self):
        return self._determinant_recursive()



lst1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
lst2 = [3, 2, 7, 5, 9, 1, 4, 6, 8]

matrix1 = Matrix(3, lst1)
matrix2 = Matrix(3, lst2)
matrix3 = matrix1 + matrix2
matrix4 = matrix1 - matrix2
matrix5 = matrix3 * matrix4
matrix6 = matrix4 * matrix3

matrix7 = matrix1 * 3
print(matrix7.values)

# print(matrix1.values)
# print(matrix2.values)
# print(matrix3.values)
# print(matrix1 == matrix2)
# print(matrix4.values)
# print(matrix5.values)
# print(matrix6.values)
# print(matrix2.values)