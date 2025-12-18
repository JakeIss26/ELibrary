from collections import defaultdict

class TitleIndex:
    def __init__(self):
        self.index = defaultdict(list)

    def build(self, books):
        self.index.clear()
        for b in books:
            self.index[b.title.lower()].append(b.id)

    def search(self, title: str):
        return self.index.get(title.lower(), [])
