class Matrix:
    @staticmethod
    def _clean(value):
        if abs(value) < 1e-10:
            return 0.0
        return value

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
        new_values = [self._clean(operation(self.values[i][j], other.values[i][j]))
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
            new_values = [self._clean(other * self.values[i][j]) for i in range(self.size) for j in range(self.size)]
            return Matrix(self.size, new_values)
        if self.size != other.size:
            raise ValueError('Matrix sizes must be equal for multiplication')
        new_values = []
        for i in range(self.size):
            for j in range(self.size):
                new_value = 0
                for k in range(self.size):
                    new_value += self.values[i][k] * other.values[k][j]
                new_values.append(self._clean(round(new_value, 4)))
        return Matrix(self.size, new_values)

    def __rmul__(self, other):
        if not isinstance(other, int | float):
            raise TypeError('Can only multiply by int or float!')
        return self.__mul__(other)

    def _get_minor(self, i, j):
        minor = [row[:j] + row[j + 1:] for row in self.values[:i] + self.values[i + 1:]]
        values = []
        for row in minor:
            for el in row:
                values.append(el)
        return Matrix(self.size-1, values)

    def _determinant_recursive(self):
        if self.size == 1:
            return self.values[0][0]
        if self.size == 2:
            return self._clean(round(self.values[0][0] * self.values[1][1] - self.values[1][0] * self.values[0][1], 4))
        det = 0
        for j in range(self.size):
            minor = self._get_minor(0, j)
            det += (-1)**j * self.values[0][j] * minor._determinant_recursive()
        return self._clean(det)

    def determinant(self):
        return self._determinant_recursive()

    def _get_adjoint(self):
        values = []
        for i in range(self.size):
            for j in range(self.size):
                minor = self._get_minor(i, j)
                minor_det = (-1)**(i+j) * minor.determinant()
                values.append(self._clean(minor_det))
        return Matrix(self.size, values)

    def transpose(self):
        values = []
        for j in range(self.size):
            for i in range(self.size):
                values.append(self.values[i][j])
        return Matrix(self.size, values)

    def inverse(self):
        det = self.determinant()
        if abs(det) < 1e-10:
            raise ValueError('Matrix is singular (determinant = 0)!')
        matrix_adj = self._get_adjoint().transpose()
        matrix_inverse = (1 / det) * matrix_adj
        new_values = [round(matrix_inverse.values[i][j], 5) for i in range(matrix_inverse.size) for j in range(matrix_inverse.size)]
        return Matrix(matrix_inverse.size, new_values)



lst1 = [1, 2, 3,
        4, 5, 6,
        7, 8, 9]
lst2 = [3, 2, 7, 5, 9, 1, 4, 6, 8]

matrix1 = Matrix(3, lst1)
matrix2 = Matrix(3, lst2)
matrix3 = matrix1 + matrix2
matrix4 = matrix1 - matrix2
matrix5 = matrix3 * matrix4
matrix6 = matrix4 * matrix3
matrix7 = matrix1 * 3

matrix_inv = matrix2.inverse()
print(matrix2.determinant())
print(matrix_inv.values)
print((matrix2 * matrix_inv).values)

# print(matrix1.values)
# print(matrix2.values)
# print(matrix3.values)
# print(matrix1 == matrix2)
# print(matrix4.values)
# print(matrix5.values)
# print(matrix6.values)
# print(matrix2.values)