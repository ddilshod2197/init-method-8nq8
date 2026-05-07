class Arxitektor:
    def __init__(self, ism, familiya, tajriba):
        self.ism = ism
        self.familiya = familiya
        self.tajriba = tajriba

    def info(self):
        print(f"Ismi: {self.ism}")
        print(f"Familiyasi: {self.familiya}")
        print(f"Tajribasi: {self.tajriba} yil")

arxitektor = Arxitektor("Ali", "Valiyev", 10)
arxitektor.info()
```

```python
class Arxitektor:
    def __init__(self, ism, familiya, tajriba):
        self.ism = ism
        self.familiya = familiya
        self.tajriba = tajriba

    def __str__(self):
        return f"Ismi: {self.ism}\nFamiliyasi: {self.familiya}\nTajribasi: {self.tajriba} yil"

arxitektor = Arxitektor("Ali", "Valiyev", 10)
print(arxitektor)
