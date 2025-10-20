class Link:
    """Store a link in Planar Diagram (PD) notation."""

    def __init__(self, pd_code):
        self.pd = [list(c) for c in pd_code]

    def num_crossings(self):
        return len(self.pd)

    def edges(self):
        return sorted({x for c in self.pd for x in c})

    def __repr__(self):
        return f"Link({self.pd})"
