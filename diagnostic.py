"""Adaptive skill-gap diagnostic over a prerequisite graph.

Skills form a DAG (fractions need division, division needs multiplication...). The diagnostic
asks about the skill in the middle of the unknown region first: a correct answer marks that
skill and all its prerequisites as known; a wrong answer marks it and everything that depends
on it as not known. So a learner's gaps are found in far fewer questions than a full test,
and the output is a learning path that starts at the deepest gap."""
from collections import deque


class Graph:
    def __init__(self, prereqs):
        self.pre = {k: set(v) for k, v in prereqs.items()}
        self.post = {k: set() for k in self.pre}
        for k, v in self.pre.items():
            for p in v:
                self.post[p].add(k)

    def closure(self, start, edges):
        seen, q = set(), deque([start])
        while q:
            n = q.popleft()
            for m in edges[n]:
                if m not in seen:
                    seen.add(m)
                    q.append(m)
        return seen

    def ancestors(self, s):
        return self.closure(s, self.pre)

    def descendants(self, s):
        return self.closure(s, self.post)

    def topo(self, subset):
        order, done = [], set()
        def visit(n):
            if n in done:
                return
            for p in sorted(self.pre[n]):
                if p in subset:
                    visit(p)
            done.add(n)
            order.append(n)
        for n in sorted(subset):
            visit(n)
        return order


def run(graph, answer):
    """answer(skill) -> True if the learner shows mastery. Returns (known, gaps, questions_asked)."""
    known, gaps, asked = set(), set(), []
    unknown = set(graph.pre)
    while unknown:
        # pick the skill that splits the unknown region most evenly
        def score(s):
            up = len((graph.ancestors(s) | {s}) & unknown)
            down = len((graph.descendants(s) | {s}) & unknown)
            return -min(up, down), s
        s = min(unknown, key=score)
        asked.append(s)
        if answer(s):
            newly = (graph.ancestors(s) | {s}) & unknown
            known |= newly
        else:
            newly = (graph.descendants(s) | {s}) & unknown
            gaps |= newly
        unknown -= newly
    return known, gaps, asked


def learning_path(graph, gaps):
    return graph.topo(gaps)
