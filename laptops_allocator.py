from dataclasses import dataclass
from enum import Enum
from typing import List, Dict, Tuple
import math

class OperatingSystem(Enum):
    MACOS = "macOS"
    ARCH = "Arch Linux"
    UBUNTU = "Ubuntu"

@dataclass(frozen=True)
class Person:
    name: str
    age: int
    # Sorted in order of preference, most preferred is first.
    preferred_operating_system: Tuple[OperatingSystem,...]


@dataclass(frozen=True)
class Laptop:
    id: int
    manufacturer: str
    model: str
    screen_size_in_inches: float
    operating_system: OperatingSystem

def allocate_laptops(people: List[Person], laptops: List[Laptop]) -> Dict[Person, Laptop]:
    n = len(people)
    m = len(laptops)
    size = max(n, m)

    # Cost matrix (square)
    cost = [[100 for _ in range(size)] for _ in range(size)]

    def sadness(person: Person, laptop: Laptop) -> int:
        if laptop.operating_system in person.preferred_operating_system:
            return person.preferred_operating_system.index(laptop.operating_system)
        return 100
    
    

    # Fill costs
    for i in range(n):
        for j in range(m):
            cost[i][j] = sadness(people[i], laptops[j])

    # Hungarian Algorithm
    u = [0] * (size + 1)
    v = [0] * (size + 1)
    p = [0] * (size + 1)
    way = [0] * (size + 1)

    for i in range(1, size + 1):
        p[0] = i
        minv = [math.inf] * (size + 1)
        used = [False] * (size + 1)
        j0 = 0

        while True:
            used[j0] = True
            i0 = p[j0]
            delta = math.inf
            j1 = 0

            for j in range(1, size + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j

            for j in range(size + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta

            j0 = j1
            if p[j0] == 0:
                break

        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1

    # Build result mapping
    result: Dict[Person, Laptop] = {}

    for j in range(1, size + 1):
        i = p[j]
        if i <= n and j <= m:
            result[people[i - 1]] = laptops[j - 1]

    return result

def total_sadness(result: Dict[Person, Laptop]) -> int:
    total = 0
    for person, laptop in result.items():
        if laptop.operating_system in person.preferred_operating_system:
            total += person.preferred_operating_system.index(laptop.operating_system)
        else:
            total += 100
    return total


if __name__ == "__main__":
    people = [
        Person("Alice", 25, (OperatingSystem.UBUNTU, OperatingSystem.MACOS)),
        Person("Bob", 30, (OperatingSystem.MACOS, OperatingSystem.ARCH)),
    ]

    laptops = [
        Laptop(1, "Apple", "MacBook Pro", 14, OperatingSystem.MACOS),
        Laptop(2, "Dell", "XPS", 13, OperatingSystem.UBUNTU),
    ]

    result = allocate_laptops(people, laptops)

    for person in people: 
        laptop = result[person]
        print(f"{person.name} -> {laptop.manufacturer} {laptop.model} ({laptop.operating_system.value})")

print("Total sadness:", total_sadness(result))
