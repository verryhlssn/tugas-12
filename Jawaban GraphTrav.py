class Graph:  # Mendefinisikan class Graph
    def __init__(self, gdict=None):  # Constructor untuk membuat graph
        if gdict is None:  # Jika tidak ada dictionary yang diberikan
            gdict = {}  # Membuat dictionary kosong
        self.gdict = gdict  # Menyimpan graph ke dalam atribut class
    
    def addEdge(self, vertex, edge):  # Menambahkan edge ke sebuah vertex
        self.gdict[vertex].append(edge)  # Menambahkan edge ke daftar tetangga vertex
    
    def bfs(self, vertex):  # Fungsi Breadth First Search (BFS)
        visited = [vertex]  # Menyimpan vertex yang sudah dikunjungi
        queue = [vertex]  # Membuat queue dan memasukkan vertex awal
        while queue:  # Selama queue masih berisi data
            deVertex = queue.pop(0)  # Mengambil elemen paling depan dari queue
            print(deVertex)  # Menampilkan vertex yang sedang dikunjungi
            for adjacentVertex in self.gdict[deVertex]:  # Menelusuri semua tetangga vertex
                if adjacentVertex not in visited:  # Jika tetangga belum dikunjungi
                    visited.append(adjacentVertex)  # Menandai sebagai sudah dikunjungi
                    queue.append(adjacentVertex)  # Memasukkan tetangga ke queue
    
    def dfs(self, vertex):  # Fungsi Depth First Search (DFS)
        visited = [vertex]  # Menyimpan vertex yang sudah dikunjungi
        stack = [vertex]  # Membuat stack dan memasukkan vertex awal
        while stack:  # Selama stack masih berisi data
            popVertex = stack.pop()  # Mengambil elemen paling atas dari stack
            print(popVertex)  # Menampilkan vertex yang sedang dikunjungi
            for adjacentVertex in self.gdict[popVertex]:  # Menelusuri semua tetangga vertex
                if adjacentVertex not in visited:  # Jika tetangga belum dikunjungi
                    visited.append(adjacentVertex)  # Menandai sebagai sudah dikunjungi
                    stack.append(adjacentVertex)  # Memasukkan tetangga ke stack
    
customDict = {  # Membuat dictionary yang merepresentasikan graph
    "a": ["b", "c"],  # Vertex a terhubung ke b dan c
    "b": ["a", "d", "e"],  # Vertex b terhubung ke a, d, dan e
    "c": ["a", "e"],  # Vertex c terhubung ke a dan e
    "d": ["b", "e", "f"],  # Vertex d terhubung ke b, e, dan f
    "e": ["d", "f", "c"],  # Vertex e terhubung ke d, f, dan c
    "f": ["d", "e"]  # Vertex f terhubung ke d dan e
}

g = Graph(customDict)  # Membuat objek Graph menggunakan dictionary

g.dfs("a")  # Menjalankan pencarian DFS mulai dari vertex a

# jawaban/output:

# a
# c
# e
# f
# d
# b