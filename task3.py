import heapq


def minimize_connection_cost(cables):
    if not cables:
        return 0
    if len(cables) == 1:
        return 0  # If there is only one cable, no connection is needed

    # Convert the list of cables into a min-heap in place.
    # This operation is O(N).
    heapq.heapify(cables)
    
    total_cost = 0
    
    # While there is more than one cable in the heap
    while len(cables) > 1:
        # Extract the two shortest cables (smallest elements)
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)
        
        # Cost of connecting them
        current_cost = first + second
        total_cost += current_cost
        
        # Push the newly connected cable back into the heap
        heapq.heappush(cables, current_cost)
        
    return total_cost


if __name__ == "__main__":
  # Example: we have 4 cables with lengths 4, 3, 2, and 6.
  # Steps:
  # 1. Connect 2 and 3 (cost 5). Cables now: [4, 6, 5]
  # 2. Connect 4 and 5 (cost 9). Cables now: [6, 9]
  # 3. Connect 6 and 9 (cost 15). One cable remains.
  # Total cost: 5 + 9 + 15 = 29.

  cable_lengths = [4, 3, 2, 6]
  min_cost = minimize_connection_cost(cable_lengths)

  print(f"Task 3 -> Minimum cost to connect cables: {min_cost}")  # Expected: 29