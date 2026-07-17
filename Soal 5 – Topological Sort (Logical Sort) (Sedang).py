# Soal 5 – Topological Sort (Logical Sort) (Sedang)

# Soal

# Sebuah mata kuliah memiliki prasyarat sebagai berikut.

# Mata Kuliah    Prasyarat
# A    -
# B    A
# C    A
# D    B
# E    B, C
# F    D, E

# Representasikan hubungan tersebut sebagai Directed Acyclic Graph (DAG).

# Implementasikan algoritma Topological Sort menggunakan:
# DFS atau
# Kahn Algorithm (Queue)

# Program harus menghasilkan salah satu urutan yang valid.

# Contoh:

# A
# B
# C
# D
# E
# F

# atau

# A
# C
# B
# E
# D
# F

# Pertanyaan Analisis

# Mengapa Topological Sort hanya dapat diterapkan pada DAG?
# Apa yang terjadi apabila graph memiliki siklus?

# Soal 5 – Topological Sort (Logical Sort)

# Pembahasan

# Topological Sort adalah algoritma yang digunakan untuk menentukan urutan pengerjaan suatu pekerjaan yang memiliki hubungan ketergantungan (dependency).

# Topological Sort hanya dapat diterapkan pada Directed Acyclic Graph (DAG), yaitu graph berarah yang tidak memiliki siklus (cycle).

# Contoh penerapan:
# Urutan pengambilan mata kuliah
# Instalasi perangkat lunak
# Build system
# Workflow project
# Dependency package
# Penjadwalan pekerjaan

# Data Mata Kuliah

# Mata Kuliah    Prasyarat
# A    -
# B    A
# C    A
# D    B
# E    B, C
# F    D, E

# Representasi Graph

# Hubungan prasyarat:
# A → B
# A → C
# B → D
# B → E
# C → E
# D → F
# E → F

# Ilustrasi graph:

#         A
#       /   \
#      B     C
#     / \   /
#    D   E
#     \ /
#      F

# Metode Penyelesaian

# Terdapat dua algoritma utama untuk Topological Sort.
# DFS (Depth First Search)
# Kahn Algorithm (Queue)

# Pada jawaban ini digunakan Kahn Algorithm karena lebih mudah dipahami dan sekaligus dapat mendeteksi adanya siklus pada graph.

# Konsep Kahn Algorithm

# Setiap vertex memiliki nilai In-Degree, yaitu jumlah edge yang masuk ke vertex tersebut.

# Contoh:

# A → B
# A → C

# Maka:

# Vertex    In-Degree
# A    0
# B    1
# C    1

# Langkah algoritma:
# Hitung seluruh in-degree.
# Masukkan semua vertex yang memiliki in-degree = 0 ke Queue.
# Ambil vertex dari Queue.
# Cetak vertex.
# Kurangi in-degree semua tetangganya.
# Jika ada tetangga yang menjadi 0, masukkan ke Queue.
# Ulangi hingga Queue kosong.

# Contoh Output

# Topological Sort :

# A
# B
# C
# D
# E
# F

# Karena urutan topological tidak tunggal, output berikut juga benar:

# A
# C
# B
# E
# D
# F

# atau

# A
# B
# D
# C
# E
# F

# Selama seluruh prasyarat tetap dipenuhi.

# Simulasi Algoritma

# Langkah 1

# Hitung In-Degree.

# Vertex    In-Degree
# A    0
# B    1
# C    1
# D    1
# E    2
# F    2

# Queue
# [A]

# Langkah 2

# Ambil
# A

# Output
# A

# Kurangi:
# B = 0
# C = 0

# Queue
# [B C]

# Langkah 3

# Ambil
# B

# Output
# A B

# Kurangi:
# D = 0
# E = 1

# Queue
# [C D]

# Langkah 4

# Ambil
# C

# Output
# A B C

# Kurangi:
# E = 0

# Queue
# [D E]

# Langkah 5

# Ambil
# D

# Output
# A B C D

# Kurangi:
# F = 1

# Queue
# [E]

# Langkah 6

# Ambil
# E

# Output
# A B C D E

# Kurangi:
# F = 0

# Queue
# [F]

# Langkah 7

# Ambil
# F

# Output
# A B C D E F

# Queue kosong.

# Program selesai.

# Visualisasi Proses

# Queue
# [A]
# ↓
# [B C]
# ↓
# [C D]
# ↓
# [D E]
# ↓
# [E]
# ↓
# [F]
# ↓
# Kosong

# Output
# A B C D E F

# Jawaban Pertanyaan Analisis

# 1. Mengapa Topological Sort hanya dapat diterapkan pada DAG?

# Topological Sort bertujuan menghasilkan urutan penyelesaian suatu pekerjaan berdasarkan hubungan ketergantungan (dependency). Agar urutan tersebut dapat ditentukan, graph harus berbentuk Directed Acyclic Graph (DAG), yaitu graph berarah yang tidak memiliki siklus.

# Jika graph mengandung siklus, maka akan terjadi ketergantungan melingkar. Misalnya:

# A → B
# B → C
# C → A

# Artinya:
# A bergantung pada C
# C bergantung pada B
# B bergantung pada A

# Tidak ada simpul yang dapat dikerjakan terlebih dahulu karena masing-masing saling menunggu. Oleh sebab itu, tidak mungkin membentuk urutan yang valid.

# 2. Apa yang terjadi apabila graph memiliki siklus?

# Jika graph memiliki siklus, maka:
# Tidak semua simpul akan memiliki in-degree = 0.
# Queue akan kosong sebelum seluruh simpul diproses.
# Jumlah simpul yang berhasil diproses lebih sedikit daripada jumlah simpul pada graph.

# Contoh:

# A → B
# ↑   ↓
# └── C

# In-degree:

# Vertex    In-Degree
# A    1
# B    1
# C    1

# Tidak ada simpul yang memiliki in-degree = 0, sehingga Queue kosong sejak awal dan algoritma berhenti tanpa menghasilkan urutan topological.

# Program akan menampilkan:

# Graph memiliki cycle.
# Topological Sort tidak dapat dilakukan.

# Analisis Kompleksitas

# Misalkan:
# V = jumlah vertex
# E = jumlah edge

# Time Complexity
# Menghitung in-degree: O(E)
# Memasukkan simpul dengan in-degree 0 ke Queue: O(V)
# Memproses seluruh vertex dan edge: O(V + E)

# Total kompleksitas waktu:
# O(V + E)

# Space Complexity

# Struktur data yang digunakan:
# Adjacency List: O(V + E)
# Dictionary indegree: O(V)
# Queue: O(V)
# List hasil Topological Sort: O(V)

# Sehingga kompleksitas ruang adalah:
# O(V + E)

# Kesimpulan
# Topological Sort merupakan algoritma penting untuk menentukan urutan pekerjaan yang memiliki hubungan ketergantungan.
# Algoritma ini hanya dapat diterapkan pada Directed Acyclic Graph (DAG). Pada implementasi menggunakan Kahn Algorithm,
# simpul diproses berdasarkan nilai in-degree, sehingga selain menghasilkan urutan yang valid,
# algoritma juga mampu mendeteksi keberadaan siklus.
# Kompleksitas waktu sebesar O(V + E) menjadikannya efisien untuk berbagai aplikasi,
# seperti penjadwalan tugas, pengambilan mata kuliah berdasarkan prasyarat, manajemen dependensi perangkat lunak,
# dan proses kompilasi.

# kode:

from collections import deque

# ===========================================
# Graph Mata Kuliah
# ===========================================

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['E'],
    'D': ['F'],
    'E': ['F'],
    'F': []
}

# ===========================================
# Menghitung In-Degree
# ===========================================

indegree = {}

for vertex in graph:
    indegree[vertex] = 0

for vertex in graph:
    for neighbor in graph[vertex]:
        indegree[neighbor] += 1

# ===========================================
# Queue
# ===========================================

queue = deque()

for vertex in indegree:
    if indegree[vertex] == 0:
        queue.append(vertex)

topological_order = []

while queue:

    vertex = queue.popleft()

    topological_order.append(vertex)

    for neighbor in graph[vertex]:

        indegree[neighbor] -= 1

        if indegree[neighbor] == 0:
            queue.append(neighbor)

# ===========================================
# Hasil
# ===========================================

if len(topological_order) == len(graph):

    print("Topological Sort :")

    for course in topological_order:
        print(course)

else:

    print("Graph memiliki cycle.")

# jawaban/output:

# Topological Sort :

# A
# B
# C
# D
# E
# F