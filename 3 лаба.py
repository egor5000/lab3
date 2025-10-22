def read_matrix(filename):
    return [list(map(int, line.split())) for line in open(filename, encoding="utf-8")]

def print_matrix(m, name):
    print(f"\n{name}:")
    for row in m:
        print(" ".join(f"{x:4}" for x in row))

def transpose(m):
    return [list(row) for row in zip(*m)]

def get_diagonal_regions(n):
    a1, a2, a3, a4 = [], [], [], []
    for i in range(n):
        for j in range(n):
            if i < j and i + j < n - 1:      
                a1.append((i, j))
            elif i < j and i + j > n - 1:    
                a2.append((i, j))
            elif i > j and i + j > n - 1:    
                a3.append((i, j))
            elif i > j and i + j < n - 1:    
                a4.append((i, j))
    return a1, a2, a3, a4

def build_F(A):
    n = len(A)
    F = [row[:] for row in A]
    a1, a2, a3, a4 = get_diagonal_regions(n)

    zero_count = sum(1 for i, j in a3 if j % 2 == 0 and A[i][j] == 0)
    sum_even_rows = sum(A[i][j] for i, j in a1 if i % 2 == 1)

    print(f"\nСтатистика для условия:")
    print(f"  Нулей в нечётных столбцах области 3: {zero_count}")
    print(f"  Сумма чисел в чётных строках области 1: {sum_even_rows}")

    if zero_count > sum_even_rows:
        # Симметрично: 2 <-> 3 относительно главной диагонали
        print("\nПерестановка: область 2 ↔ область 3 (СИММЕТРИЧНО по главной диагонали).")
        print("Пары ячеек (i,j) ↔ (j,i):")
        for (i, j) in a2:
            ii, jj = j, i
            print(f"  (2) ({i},{j}) ↔ (3) ({ii},{jj})")
            F[i][j], F[ii][jj] = F[ii][jj], F[i][j]
    else:
        # НЕсимметрично: 3 <-> 4. Верх 3 → низ-влево 4.
        print("\nПерестановка: область 3 ↔ область 4 (НЕСИММЕТРИЧНО: верх 3 → низ-влево 4).")
        a3_order = sorted(a3)                               
        a4_order = sorted(a4, key=lambda t: (-t[0], -t[1])) 
        print("Пары ячеек (3) (i,j) ↔ (4) (i,j):")
        for (i3, j3), (i4, j4) in zip(a3_order, a4_order):
            print(f"  (3) ({i3},{j3}) ↔ (4) ({i4},{j4})")
            F[i3][j3], F[i4][j4] = F[i4][j4], F[i3][j3]

    return F, zero_count, sum_even_rows

def matrix_mult(A, B):
    n = len(A)
    R = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = 0
            for k in range(n):
                s += A[i][k] * B[k][j]
            R[i][j] = s
    return R

def scalar_mult_matrix(K, M):
    n = len(M)
    return [[K * M[i][j] for j in range(n)] for i in range(n)]

def matrix_subtract(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


K = int(input("Введите K: "))
A = read_matrix("matrix.txt")

F, zero_count, sum_even_rows = build_F(A)

A_F = matrix_mult(A, F)
F_T = transpose(F)
K_F_T = scalar_mult_matrix(K, F_T)
result = matrix_subtract(A_F, K_F_T)

print_matrix(A, "Исходная матрица A")
print_matrix(F, "Матрица F после преобразования")
print_matrix(result, "Результат выражения A*F - K*F^T")
