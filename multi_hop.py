# multi_hop.py

def multi_hop_retrieve(seeds, traverser, depth=2):
    visited = set()
    frontier = seeds
    all_paths = []

    for _ in range(depth):
        next_frontier = []

        for node in frontier:
            name = node["n"]["name"]
            node_type = list(node["n"].labels)[0]

            if name in visited:
                continue

            visited.add(name)

            paths = traverser.expand(name, node_type)
            all_paths.extend(paths)

            next_frontier.extend(paths)

        frontier = next_frontier

    return all_paths