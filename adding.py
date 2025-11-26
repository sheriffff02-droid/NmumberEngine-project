class NumberEngine:
    def __init__(self, use_state=True):
        self.use_state = use_state
        self.total = 0 if use_state else None

    def _validate(self, numbers):
        if not all(isinstance(n, (int, float)) for n in numbers):
            raise ValueError("All elements must be numbers")

    def add(self, *numbers):
        self._validate(numbers)
        result = sum(numbers)

        if self.use_state:
            self.total += result
            return self.total
        
        return result

    def reset(self):
        if not self.use_state:
            raise RuntimeError("Stateful mode is disabled. Reset not applicable.")
        self.total = 0

    def get_total(self):
        if not self.use_state:
            raise RuntimeError("Stateful mode is disabled. No total maintained.")
        return self.total

engine1 = NumberEngine(use_state=True)
print("Stateful Add:", engine1.add(10, 20))
print("Stateful Add:", engine1.add(5))
print("Current Total:", engine1.get_total())
engine1.reset()
print("After Reset:", engine1.get_total())

engine2 = NumberEngine(use_state=False)
print("Stateless Add:", engine2.add(10, 20, 30))
