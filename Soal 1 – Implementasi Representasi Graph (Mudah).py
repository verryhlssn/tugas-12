# Soal 1 – Implementasi Representasi Graph (Mudah)

# Soal :

# Buatlah sebuah program yang dapat merepresentasikan graph tak berarah (Undirected Graph) menggunakan Adjacency List.
# Program harus:
# Meminta jumlah simpul (vertex).
# Meminta jumlah sisi (edge).
# Memasukkan pasangan simpul yang saling terhubung.
# Menampilkan adjacency list dari graph tersebut.
# Contoh Input
# Jumlah Vertex : 5
# Jumlah Edge : 6
# 0 1
# 0 2
# 1 3
# 1 4
# 2 4
# 3 4

# Output :

# 0 -> 1 2
# 1 -> 0 3 4
# 2 -> 0 4
# 3 -> 1 4
# 4 -> 1 2 3

# Kriteria Penilaian :

# Menggunakan struktur data yang sesuai.
# Seluruh edge tersimpan dengan benar.
# Output adjacency list sesuai format.

# kode:

# ============================================
# Program Representasi Graph Menggunakan
# Adjacency List
# ============================================

# Input jumlah vertex
vertex = int(input("Jumlah Vertex : "))

# Input jumlah edge
edge = int(input("Jumlah Edge : "))

# Membuat adjacency list kosong
graph = {}

for i in range(vertex):
    graph[i] = []

print("\nMasukkan pasangan vertex:")

# Input edge
for i in range(edge):
    u, v = map(int, input().split())

    graph[u].append(v)
    graph[v].append(u)

print("\nAdjacency List")

for key in graph:
    print(key, "->", end=" ")
    for value in graph[key]:
        print(value, end=" ")
    print()

# jawaban/output:

# Jumlah Vertex : 5
# Jumlah Edge : 6
# 0 1
# 0 2
# 1 3
# 1 4
# 2 4
# 3 4

# Output :

# 0 -> 1 2
# 1 -> 0 3 4
# 2 -> 0 4
# 3 -> 1 4
# 4 -> 1 2 3