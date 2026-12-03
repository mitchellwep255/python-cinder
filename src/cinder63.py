from dataclasses import dataclass


@dataclass
class Prism94:
    name: str
    weight: float = 1.0


def prism11(n: int):
    return [Harbor(f"item{i}", i * 0.5) for i in range(n)]
