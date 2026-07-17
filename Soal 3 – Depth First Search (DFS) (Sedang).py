# Soal 3 – Depth First Search (DFS) (Sedang)

# Soal

# Implementasikan algoritma Depth First Search (DFS) menggunakan rekursi.
# Gunakan graph berikut:
#       0
#     / | \
#    1  2  3
#       |
#       4
#      / \
#     5   6

# Program harus:
# Membuat graph.
# Meminta simpul awal.
# Menampilkan urutan DFS.
# Jika dimulai dari vertex 0, salah satu hasil traversal:
# 0 1 2 4 5 6 3

# Pertanyaan Analisis
# Jelaskan perbedaan proses traversal antara BFS dan DFS pada graph tersebut.
# Soal 3 – Implementasi Depth First Search (DFS)

# Pembahasan
# Depth First Search (DFS) adalah algoritma penelusuran graph yang mengunjungi simpul sedalam mungkin sebelum kembali (backtracking) untuk mengunjungi simpul lain yang belum dikunjungi.
# DFS dapat diimplementasikan menggunakan:
# Rekursi (memanfaatkan Call Stack)
# Stack secara eksplisit
# Pada soal ini digunakan rekursi.

# Graph
#         0
#       / | \
#      1  2  3
#         |
#         4
#        / \
#       5   6

# Adjacency List:
# 0 : 1 2 3
# 1 : 0
# 2 : 0 4
# 3 : 0
# 4 : 2 5 6
# 5 : 4
# 6 : 4

# Algoritma DFS
# Kunjungi vertex awal.
# Tandai sebagai telah dikunjungi.
# Cetak vertex.
# Kunjungi seluruh tetangga yang belum dikunjungi secara rekursif.

# kode:

# =====================================
# Program DFS Menggunakan Rekursi
# =====================================

graph = {
    0: [1, 2, 3],
    1: [0],
    2: [0, 4],
    3: [0],
    4: [2, 5, 6],
    5: [4],
    6: [4]
}

visited = set()

def dfs(vertex):
    visited.add(vertex)

    print(vertex, end=" ")

    for neighbor in graph[vertex]:
        if neighbor not in visited:
            dfs(neighbor)

# Program Utama
start = int(input("Masukkan vertex awal : "))

print("\nHasil DFS : ", end="")
dfs(start)

# pertanyaan analisis tambahan:

# Jelaskan perbedaan proses traversal antara BFS dan DFS pada graph tersebut.

# BFS menelusuri graph per level dengan menggunakan Queue (FIFO), 
# sedangkan DFS menelusuri graph sedalam mungkin terlebih dahulu menggunakan Rekursi atau Stack sebelum kembali (backtracking).


# jawaban/output:

# Masukkan vertex awal : 0
# Hasil DFS : 0 1 2 4 5 6 3 