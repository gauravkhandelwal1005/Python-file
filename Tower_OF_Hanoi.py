def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return
    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)
    
num_disks = 3
print(f"Tower of Hanoi solution for {num_disks} disks:")
tower_of_hanoi(num_disks, 'A', 'B', 'C')
