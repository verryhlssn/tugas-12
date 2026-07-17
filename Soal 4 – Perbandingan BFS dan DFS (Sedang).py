# Soal 4 – Perbandingan BFS dan DFS (Sedang)

# Soal

# Buatlah sebuah program yang dapat melakukan BFS dan DFS sekaligus terhadap graph yang sama.

# Graph:
# 0 -- 1 -- 2
# |    |
# 3 -- 4
# |
# 5

# Program harus:

# Membentuk graph.
# Menampilkan hasil BFS.
# Menampilkan hasil DFS.
# Menghitung jumlah vertex yang berhasil dikunjungi.

# Output Contoh

# BFS :
# 0 1 3 2 4 5

# DFS :
# 0 1 2 4 3 5
# Jumlah Vertex = 6

# Pertanyaan Analisis

# Jelaskan mengapa urutan BFS dan DFS berbeda walaupun graph yang digunakan sama.

# Soal 4 – Implementasi BFS dan DFS Sekaligus

# Pembahasan

# Pada soal ini mahasiswa diminta mengimplementasikan dua algoritma traversal pada graph yang sama, sehingga dapat membandingkan urutan kunjungan yang dihasilkan.

# Graph:
# 0 -- 1 -- 2
# |    |
# 3 -- 4
# |
# 5

# Adjacency List

# 0 : 1 3
# 1 : 0 2 4
# 2 : 1
# 3 : 0 4 5
# 4 : 1 3
# 5 : 3

# kode:

from collections import deque

graph = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1],
    3: [0, 4, 5],
    4: [1, 3],
    5: [3]
}

# ----------------------------
# BFS
# ----------------------------
def bfs(start):

    visited = set()

    queue = deque()

    visited.add(start)

    queue.append(start)

    print("BFS :", end=" ")

    while queue:

        vertex = queue.popleft()

        print(vertex, end=" ")

        for neighbor in graph[vertex]:

            if neighbor not in visited:

                visited.add(neighbor)

                queue.append(neighbor)

    print()

    return len(visited)

# ----------------------------
# DFS
# ----------------------------
def dfs(vertex, visited):

    visited.add(vertex)

    print(vertex, end=" ")

    for neighbor in graph[vertex]:

        if neighbor not in visited:

            dfs(neighbor, visited)

# ----------------------------
# Main Program
# ----------------------------

start = int(input("Masukkan vertex awal : "))

jumlah = bfs(start)

print("DFS :", end=" ")

visited = set()

dfs(start, visited)

print()

print("\nJumlah Vertex =", jumlah)

# Jawaban Pertanyaan Analisis :

# Mengapa urutan BFS dan DFS berbeda walaupun graph yang digunakan sama?
# Perbedaan terjadi karena kedua algoritma menggunakan strategi penelusuran yang berbeda.

# BFS

# BFS selalu mengunjungi seluruh simpul yang berada pada tingkat (level) yang sama terlebih dahulu sebelum berpindah ke tingkat berikutnya. Karena menggunakan Queue (FIFO), simpul yang ditemukan lebih dahulu akan diproses lebih dahulu.

# Urutan BFS pada graph:
# 0
# ↓
# 1 3
# ↓
# 2 4 5

# Sehingga hasilnya:
# 0 1 3 2 4 5

# DFS

# DFS selalu memilih satu jalur dan menelusurinya hingga mencapai simpul terdalam sebelum kembali (backtracking) untuk mengeksplorasi jalur lain. Implementasi rekursi memanfaatkan Call Stack sehingga perilakunya menyerupai struktur Stack (LIFO).

# Urutan DFS:
# 0
# ↓
# 1
# ↓
# 2
# ↓
# kembali
# ↓
# 4
# ↓
# 3
# ↓
# 5

# Hasilnya:
# 0 1 2 4 3 5

# Analisis Kompleksitas

# Misalkan:
# V = jumlah vertex
# E = jumlah edge

# BFS
# Time Complexity: O(V+E)
# Space Complexity: O(V)

# DFS
# Time Complexity: O(V+E)
# Space Complexity: O(V)

# Kesimpulan Soal 4

# Meskipun BFS dan DFS memiliki kompleksitas waktu yang sama, yaitu O(V + E), 
# keduanya menghasilkan urutan traversal yang berbeda karena menggunakan mekanisme penelusuran yang berbeda.
# BFS lebih sesuai untuk pencarian jalur terpendek pada graph tak berbobot, sedangkan DFS lebih cocok untuk eksplorasi graph,
# deteksi siklus, pencarian komponen terhubung, dan menjadi dasar bagi algoritma seperti Topological Sort.


# jawaban/output:

# BFS : 0 1 3 2 4 5 
# DFS : 0 1 2 4 3 5 

# Jumlah Vertex = 6