from collections import defaultdict  # Mengimpor defaultdict untuk membuat dictionary dengan list sebagai nilai default

class Graph:  # Mendefinisikan class Graph
    def __init__(self, numberofVertices):  # Constructor untuk membuat graph
        self.graph = defaultdict(list)  # Membuat adjacency list kosong
        self.numberofVertices = numberofVertices  # Menyimpan jumlah vertex
    
    def addEdge(self, vertex, edge):  # Menambahkan edge dari satu vertex ke vertex lain
        self.graph[vertex].append(edge)  # Menambahkan edge ke adjacency list
    
    def topologicalSortUtil(self, v, visited, stack):  # Fungsi rekursif untuk Topological Sort
        visited.append(v)  # Menandai vertex sebagai sudah dikunjungi

        for i in self.graph[v]:  # Menelusuri semua tetangga vertex
            if i not in visited:  # Jika tetangga belum dikunjungi
                self.topologicalSortUtil(i, visited, stack)  # Melakukan DFS secara rekursif
        
        stack.insert(0, v)  # Menambahkan vertex ke awal stack setelah semua tetangga diproses
    
    def topologicalSort(self):  # Fungsi utama Topological Sort

        visited = []  # Menyimpan vertex yang sudah dikunjungi
        stack = []  # Menyimpan hasil urutan topologi

        for k in list(self.graph):  # Menelusuri seluruh vertex pada graph
            if k not in visited:  # Jika vertex belum dikunjungi
                self.topologicalSortUtil(k, visited, stack)  # Memanggil fungsi DFS
        
        print(stack)  # Menampilkan hasil Topological Sort
    
customGraph = Graph(8)  # Membuat objek Graph dengan 8 vertex

customGraph.addEdge("A", "C")  # Menambahkan edge A ke C
customGraph.addEdge("C", "E")  # Menambahkan edge C ke E
customGraph.addEdge("E", "H")  # Menambahkan edge E ke H
customGraph.addEdge("E", "F")  # Menambahkan edge E ke F
customGraph.addEdge("F", "G")  # Menambahkan edge F ke G
customGraph.addEdge("B", "D")  # Menambahkan edge B ke D
customGraph.addEdge("B", "C")  # Menambahkan edge B ke C
customGraph.addEdge("D", "F")  # Menambahkan edge D ke F

customGraph.topologicalSort()  # Menjalankan Topological Sort dan menampilkan hasil

# jawaban/output:

# ['B', 'D', 'A', 'C', 'E', 'F', 'G', 'H']