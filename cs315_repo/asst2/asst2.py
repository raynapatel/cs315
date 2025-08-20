# write a program to take the description of
# an unweighted DAG and output 3 different
# measures for each graph

# 1) total number of distinct paths (of all lengths) from 1 to n
# 2) length of longest path from 1 to n
# 3) number of distinct longest paths from 1 to n of length above


def read_graph(filename):
    with open(filename, 'r') as file:
        num_nodes = int(file.readline())
        file.readline()
        # initialize adjacency list with an empty list per node
        # using +1 to make it indexed starting at 1
        adjacent_list = [[] for _ in range(num_nodes + 1)]
        # read each edge and add to the adjacency list
        for line in file:
            u, v = map(int, line.strip().split())
            adjacent_list[u].append(v)
    return num_nodes, adjacent_list

def analyze_dag(num_nodes, adj_list):
    # initialize arrays
    # number of paths from 1 to i
    num_paths = [0] * (num_nodes + 1)
    # length of longest path from 1 to i
    long_path = [0] * (num_nodes + 1)
    # number of longest paths from 1 to i
    count_long = [0] * (num_nodes + 1)

    # Start at node 1
    num_paths[1] = 1
    count_long[1] = 1

    # Topological order is 1..N
    for u in range(1, num_nodes + 1):
        for v in adj_list[u]:
            # Update number of paths
            num_paths[v] += num_paths[u]

            # Update longest path info
            if long_path[v] < long_path[u] + 1:
                long_path[v] = long_path[u] + 1
                count_long[v] = count_long[u]
            elif long_path[v] == long_path[u] + 1:
                count_long[v] += count_long[u]

    return num_paths[num_nodes], long_path[num_nodes], count_long[num_nodes]

def main():
    import sys
    if len(sys.argv) != 2:
        print("Usage: python dag_analysis.py <input_file>")
        return

    filename = sys.argv[1]
    num_nodes, adjacent_list = read_graph(filename)
    total_paths, longest_len, num_longest = analyze_dag(num_nodes, adjacent_list)

    print(f"Total number of paths: {total_paths}")
    print(f"Longest path length: {longest_len}")
    print(f"Number of long paths: {num_longest}")

if __name__ == "__main__":
    main()