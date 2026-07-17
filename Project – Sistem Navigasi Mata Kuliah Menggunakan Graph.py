# Project – Sistem Navigasi Mata Kuliah Menggunakan Graph

# Bahasa Pemrograman: Python 3

# 1. Deskripsi Project

# Pada project ini dibuat aplikasi sederhana yang membantu mahasiswa memahami hubungan antar mata kuliah berdasarkan prasyaratnya.

# Program mengimplementasikan lima konsep utama:
# - Representasi Graph (Adjacency List)
# - Breadth First Search (BFS)
# - Depth First Search (DFS)
# - Topological Sort (Kahn Algorithm)
# - Deteksi Cycle

# Program dibuat menggunakan menu interaktif sehingga pengguna dapat mencoba seluruh fitur.

# 2. Analisis Permasalahan

# Data mata kuliah:

# Mata Kuliah          Prasyarat
# Pemrograman Dasar    -
# Struktur Data        Pemrograman Dasar
# Basis Data           Pemrograman Dasar
# Algoritma            Struktur Data
# AI                   Algoritma, Basis Data
# Machine Learning     AI

# Hubungan tersebut membentuk graph sebagai berikut:

# Pemrograman Dasar
#        │
#   ┌────┴────┐
#   │         │
# Struktur   Basis Data
# Data         │
#   │          │
# Algoritma    │
#      └───────┘
#          │
#          AI
#          │
# Machine Learning

# 3. Fitur Program

# Menu Utama

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# 4. Contoh Eksekusi Program

# Menu 1 (Tampilkan Graph)

# Pemrograman Dasar -> ['Struktur Data', 'Basis Data']
# Struktur Data -> ['Algoritma']
# Basis Data -> ['AI']
# Algoritma -> ['AI']
# AI -> ['Machine Learning']
# Machine Learning -> []

# Menu 2 (BFS)

# Input:
# Pemrograman Dasar

# Output:
# Traversal BFS
# Pemrograman Dasar
# Struktur Data
# Basis Data
# Algoritma
# AI
# Machine Learning

# Menu 3 (DFS)

# Input:
# Pemrograman Dasar

# Output:
# Traversal DFS
# Pemrograman Dasar
# Struktur Data
# Algoritma
# AI
# Machine Learning
# Basis Data

# Menu 4 (Topological Sort)

# Output:
# Urutan Pengambilan Mata Kuliah
# Pemrograman Dasar
# Struktur Data
# Basis Data
# Algoritma
# AI
# Machine Learning

# Urutan lain juga dapat benar selama memenuhi seluruh prasyarat, misalnya:
# Pemrograman Dasar
# Basis Data
# Struktur Data
# Algoritma
# AI
# Machine Learning

# Menu 5 (Deteksi Cycle)

# Output:
# Graph Valid (Tidak memiliki Cycle)

# 5. Penjelasan Setiap Fungsi

# tampil_graph()      : Menampilkan graph dalam bentuk adjacency list.
# bfs(start)          : Menelusuri graph menggunakan Breadth First Search (Queue).
# dfs(vertex, visited): Menelusuri graph menggunakan Depth First Search secara rekursif atau Stack.
# topological_sort()  : Menentukan urutan mata kuliah menggunakan Kahn Algorithm.
# cek_cycle()         : Mendeteksi apakah graph memiliki siklus (cycle).

# 6. Analisis Kompleksitas

# Misalkan:
# V = jumlah vertex
# E = jumlah edge

# Representasi Graph
# Time Complexity  : O(V + E)
# Space Complexity : O(V + E)

# BFS
# Time Complexity  : O(V + E)
# Space Complexity : O(V)

# DFS
# Time Complexity  : O(V + E)
# Space Complexity : O(V)

# Topological Sort
# Time Complexity  : O(V + E)
# Space Complexity : O(V + E)

# Deteksi Cycle
# Time Complexity  : O(V + E)
# Space Complexity : O(V + E)

# 7. Analisis Hasil

# Representasi Graph berhasil menyimpan hubungan antar mata kuliah menggunakan adjacency list sehingga proses penelusuran menjadi efisien.
# BFS menampilkan mata kuliah berdasarkan level, sehingga cocok untuk mengetahui mata kuliah yang dapat ditempuh secara bertahap.
# DFS menelusuri satu jalur hingga selesai sebelum kembali (backtracking), sehingga cocok untuk eksplorasi hubungan antar mata kuliah secara mendalam.
# Topological Sort menghasilkan urutan pengambilan mata kuliah yang memenuhi seluruh prasyarat karena graph merupakan Directed Acyclic Graph (DAG).
# Deteksi Cycle memastikan tidak ada hubungan prasyarat yang membentuk siklus. Jika terdapat cycle, urutan pengambilan mata kuliah tidak dapat ditentukan.

# 8. Kesimpulan

# Project ini berhasil mengintegrasikan Representasi Graph, Breadth First Search (BFS), Depth First Search (DFS), Topological Sort, dan Deteksi Cycle dalam satu aplikasi.
# Seluruh algoritma memiliki kompleksitas waktu O(V + E), sehingga efisien digunakan pada graph berukuran besar.
# Melalui project ini, mahasiswa dapat memahami representasi graph, traversal menggunakan BFS dan DFS, penentuan urutan pekerjaan menggunakan Topological Sort, serta deteksi siklus pada graph. Konsep-konsep tersebut banyak diterapkan pada sistem prasyarat mata kuliah, penjadwalan proyek, manajemen dependensi perangkat lunak, jaringan komputer, dan sistem navigasi.

# kode:

from collections import deque

# ===============================================
# Graph Mata Kuliah
# ===============================================

graph = {
    "Pemrograman Dasar": ["Struktur Data", "Basis Data"],
    "Struktur Data": ["Algoritma"],
    "Basis Data": ["AI"],
    "Algoritma": ["AI"],
    "AI": ["Machine Learning"],
    "Machine Learning": []
}

# ===============================================
# Menampilkan Graph
# ===============================================

def tampil_graph():
    print("\n===== DAFTAR GRAPH =====")

    for vertex in graph:
        print(f"{vertex} -> {graph[vertex]}")

# ===============================================
# Breadth First Search
# ===============================================

def bfs(start):

    visited = set()

    queue = deque()

    visited.add(start)

    queue.append(start)

    print("\nTraversal BFS")

    while queue:

        vertex = queue.popleft()

        print(vertex)

        for neighbor in graph[vertex]:

            if neighbor not in visited:

                visited.add(neighbor)

                queue.append(neighbor)

# ===============================================
# Depth First Search
# ===============================================

def dfs(vertex, visited):

    visited.add(vertex)

    print(vertex)

    for neighbor in graph[vertex]:

        if neighbor not in visited:

            dfs(neighbor, visited)

# ===============================================
# Topological Sort
# ===============================================

def topological_sort():

    indegree = {}

    for vertex in graph:
        indegree[vertex] = 0

    for vertex in graph:
        for neighbor in graph[vertex]:
            indegree[neighbor] += 1

    queue = deque()

    for vertex in indegree:
        if indegree[vertex] == 0:
            queue.append(vertex)

    hasil = []

    while queue:

        vertex = queue.popleft()

        hasil.append(vertex)

        for neighbor in graph[vertex]:

            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(hasil) != len(graph):

        print("\nGraph memiliki cycle.")
        return

    print("\nUrutan Pengambilan Mata Kuliah")

    for mata_kuliah in hasil:
        print(mata_kuliah)

# ===============================================
# Deteksi Cycle
# ===============================================

def cek_cycle():

    indegree = {}

    for vertex in graph:
        indegree[vertex] = 0

    for vertex in graph:
        for neighbor in graph[vertex]:
            indegree[neighbor] += 1

    queue = deque()

    for vertex in indegree:
        if indegree[vertex] == 0:
            queue.append(vertex)

    jumlah = 0

    while queue:

        vertex = queue.popleft()

        jumlah += 1

        for neighbor in graph[vertex]:

            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if jumlah == len(graph):
        print("\nGraph Valid (Tidak memiliki Cycle)")
    else:
        print("\nGraph Memiliki Cycle")

# ===============================================
# Menu
# ===============================================

while True:

    print("\n==============================")
    print(" SISTEM NAVIGASI MATA KULIAH")
    print("==============================")
    print("1. Tampilkan Graph")
    print("2. BFS")
    print("3. DFS")
    print("4. Topological Sort")
    print("5. Cek Cycle")
    print("6. Keluar")

    pilih = input("Pilih Menu : ")

    if pilih == "1":

        tampil_graph()

    elif pilih == "2":

        start = input("Masukkan Mata Kuliah Awal : ")

        if start in graph:
            bfs(start)
        else:
            print("Mata kuliah tidak ditemukan.")

    elif pilih == "3":

        start = input("Masukkan Mata Kuliah Awal : ")

        if start in graph:

            print("\nTraversal DFS")

            visited = set()

            dfs(start, visited)

        else:
            print("Mata kuliah tidak ditemukan.")

    elif pilih == "4":

        topological_sort()

    elif pilih == "5":

        cek_cycle()

    elif pilih == "6":

        print("Program selesai.")
        break

    else:

        print("Pilihan tidak tersedia.")

# jawaban/output:

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# Pilih Menu : 1

# ===== DAFTAR GRAPH =====
# Pemrograman Dasar -> ['Struktur Data', 'Basis Data']
# Struktur Data -> ['Algoritma']
# Basis Data -> ['AI']
# Algoritma -> ['AI']
# AI -> ['Machine Learning']
# Machine Learning -> []

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# Pilih Menu : 2
# Masukkan Mata Kuliah Awal : Pemrograman Dasar

# Traversal BFS
# Pemrograman Dasar
# Struktur Data
# Basis Data
# Algoritma
# AI
# Machine Learning

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# Pilih Menu : 3
# Masukkan Mata Kuliah Awal : Pemrograman Dasar

# Traversal DFS
# Pemrograman Dasar
# Struktur Data
# Algoritma
# AI
# Machine Learning
# Basis Data

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# Pilih Menu : 4

# Urutan Pengambilan Mata Kuliah
# Pemrograman Dasar
# Struktur Data
# Basis Data
# Algoritma
# AI
# Machine Learning

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# Pilih Menu : 5

# Graph Valid (Tidak memiliki Cycle)

# ==============================
# SISTEM NAVIGASI MATA KULIAH
# ==============================
# 1. Tampilkan Graph
# 2. BFS
# 3. DFS
# 4. Topological Sort
# 5. Cek Cycle
# 6. Keluar

# Pilih Menu : 6

# Program selesai.