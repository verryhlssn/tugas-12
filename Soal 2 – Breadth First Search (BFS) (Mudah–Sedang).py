# Soal 2 – Breadth First Search (BFS) (Mudah–Sedang)

# Soal

# Diketahui graph berikut:
#       A
#     /   \
#    B     C
#   / \   / \
#  D   E F   G
# Implementasikan algoritma Breadth First Search (BFS) menggunakan Queue.

# Program harus:

# Membentuk graph di atas.
# Meminta simpul awal.
# Menampilkan urutan traversal BFS.
# Jika simpul awal adalah A, maka outputnya:
# A B C D E F G

# Pertanyaan Tambahan

# Mengapa BFS menggunakan Queue?
# Berapa kompleksitas waktu BFS?

# Pembahasan

# Breadth First Search (BFS) adalah algoritma penelusuran graph yang mengunjungi seluruh tetangga suatu simpul terlebih dahulu sebelum berpindah ke level berikutnya.

# BFS menggunakan Queue (FIFO):
# Prinsip kerjanya:
# Masuk Queue
# ↓
# Kunjungi
# ↓
# Masukkan semua tetangga
# ↓
# Ulangi
# Graph
#         A
#       /   \
#      B     C
#     / \   / \
#    D   E F   G

# Representasi adjacency list :

# A : B C
# B : A D E
# C : A F G
# D : B
# E : B
# F : C
# G : C

# Algoritma BFS :

# Masukkan vertex awal ke Queue.
# Tandai vertex sebagai visited.
# Selama Queue tidak kosong:
# Ambil elemen paling depan.
# Cetak.
# Masukkan seluruh tetangganya yang belum dikunjungi.

# kode:

from collections import deque

# Graph menggunakan adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F', 'G'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C'],
    'G': ['C']
}

# Fungsi BFS
def bfs(graph, start):

    visited = set()

    queue = deque()

    visited.add(start)

    queue.append(start)

    print("\nHasil BFS : ", end="")

    while queue:

        vertex = queue.popleft()

        print(vertex, end=" ")

        for neighbor in graph[vertex]:

            if neighbor not in visited:

                visited.add(neighbor)

                queue.append(neighbor)


# Program utama
start = input("Masukkan vertex awal : ")

bfs(graph, start)

#pertanyaan tambahan:

# Mengapa BFS menggunakan Queue?
# BFS menggunakan Queue (FIFO) agar simpul yang masuk lebih dulu diproses lebih dulu, sehingga penelusuran dilakukan per level.

# Berapa kompleksitas waktu BFS?
# Kompleksitas waktu BFS adalah O(V + E), karena setiap vertex (V) dan edge (E) dikunjungi maksimal satu kali.


# jawaban/output:

# Masukkan vertex awal : A
# Hasil BFS : A B C D E F G