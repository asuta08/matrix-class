class Matrix:
    def __init__(self, size, values):
        self.size = size
        self.values = [[values[i + size * j] for i in range(size)] for j in range(size)]

    def __eq__(self, other):
        if self.size == other.size and self.values == other.values:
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

    def get_matrix(self):
        return self.values



lst1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
lst2 = [3, 2, 7, 5, 9, 1, 4, 6, 8]

matrix1 = Matrix(3, lst1)
matrix2 = Matrix(3, lst2)

print(matrix1.get_matrix())
print(matrix2.get_matrix())

print(matrix1 == matrix2)

matrix3 = matrix1 + matrix2
print(matrix3.get_matrix())

matrix4 = matrix1 - matrix2
print(matrix4.get_matrix())

matrix5 = matrix3 * matrix4
print(matrix5.get_matrix())

matrix6 = matrix4 * matrix3
print(matrix6.get_matrix())