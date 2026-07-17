class Graph:  # Mendefinisikan class Graph
    def __init__(self):  # Constructor yang dijalankan saat objek dibuat
        self.adjacency_list = {}  # Membuat dictionary kosong untuk menyimpan graph
    
    def add_vertex(self, vertex):  # Menambahkan simpul (vertex) baru
        if vertex not in self.adjacency_list.keys():  # Memastikan vertex belum ada
            self.adjacency_list[vertex] = []  # Membuat list tetangga kosong
            return True  # Mengembalikan True jika berhasil ditambahkan
        return False  # Mengembalikan False jika vertex sudah ada
    
    def print_graph(self):  # Menampilkan isi graph
        for vertex in self.adjacency_list:  # Menelusuri setiap vertex
            print(vertex, ":", self.adjacency_list[vertex])  # Menampilkan vertex beserta tetangganya
    
    def add_edge(self, vertex1, vertex2):  # Menambahkan edge antara dua vertex
        if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():  # Memastikan kedua vertex ada
            self.adjacency_list[vertex1].append(vertex2)  # Menambahkan vertex2 ke daftar tetangga vertex1
            self.adjacency_list[vertex2].append(vertex1)  # Menambahkan vertex1 ke daftar tetangga vertex2
            return True  # Mengembalikan True jika berhasil
        return False  # Mengembalikan False jika salah satu vertex tidak ada
    
    def remove_edge(self, vertex1, vertex2):  # Menghapus edge antara dua vertex
        if vertex1 in self.adjacency_list.keys() and vertex2 in self.adjacency_list.keys():  # Memastikan kedua vertex ada
            try:  # Mencoba menghapus edge
                self.adjacency_list[vertex1].remove(vertex2)  # Menghapus vertex2 dari daftar tetangga vertex1
                self.adjacency_list[vertex2].remove(vertex1)  # Menghapus vertex1 dari daftar tetangga vertex2
            except ValueError:  # Jika edge tidak ditemukan
                pass  # Mengabaikan error
            return True  # Mengembalikan True
        return False  # Mengembalikan False jika vertex tidak ada
    
    def remove_vertex(self, vertex):  # Menghapus sebuah vertex beserta semua edge yang terhubung
        if vertex in self.adjacency_list.keys():  # Memastikan vertex ada
            for other_vertex in self.adjacency_list[vertex]:  # Menelusuri semua tetangga vertex
                self.adjacency_list[other_vertex].remove(vertex)  # Menghapus hubungan ke vertex tersebut
            del self.adjacency_list[vertex]  # Menghapus vertex dari graph
            return True  # Mengembalikan True jika berhasil
        return False  # Mengembalikan False jika vertex tidak ditemukan

my_graph = Graph()  # Membuat objek Graph

my_graph.add_vertex("A")  # Menambahkan vertex A
my_graph.add_vertex("B")  # Menambahkan vertex B
my_graph.add_vertex("C")  # Menambahkan vertex C
my_graph.add_vertex("D")  # Menambahkan vertex D

my_graph.add_edge("A", "B")  # Menambahkan edge A-B
my_graph.add_edge("A", "C")  # Menambahkan edge A-C
my_graph.add_edge("A", "D")  # Menambahkan edge A-D
my_graph.add_edge("B", "C")  # Menambahkan edge B-C
my_graph.add_edge("C", "D")  # Menambahkan edge C-D

my_graph.print_graph()  # Menampilkan graph sebelum penghapusan

my_graph.remove_vertex("A")  # Menghapus vertex A beserta seluruh edge yang terhubung

print("After remove..")  # Menampilkan informasi setelah penghapusan

my_graph.print_graph()  # Menampilkan graph setelah vertex A dihapus

# jawaban/output:

# A : ['B', 'C', 'D']
# B : ['A', 'C']
# C : ['A', 'B', 'D']
# D : ['A', 'C']
# After remove..
# B : ['C']
# C : ['B', 'D']
# D : ['C']