import heapq

def huffman(chars, freq):

    # Combine characters and frequencies
    h = [(f, c) for c, f in zip(chars, freq)]

    # Create Min Heap
    heapq.heapify(h)

    # Build Huffman Tree
    while len(h) > 1:

        a = heapq.heappop(h)
        b = heapq.heappop(h)

        heapq.heappush(h, (a[0] + b[0], (a[1], b[1])))

    # Generate Huffman Codes
    def code(tree, c=""):

        if isinstance(tree, str):
            print(tree, ":", c)

        else:
            code(tree[0], c + "0")
            code(tree[1], c + "1")

    code(h[0][1])

    return h[0]


# Main Program
n = int(input("Enter number of characters: "))

chars = input("Enter characters: ").split()

freq = list(map(int, input("Enter frequencies: ").split()))

tree = huffman(chars, freq)

print("Huffman Tree:", tree)
