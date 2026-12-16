import json
from diagnostic import Graph, run, learning_path
G = Graph(json.load(open("data/math_skills.json")))

def check(mastered):
    known, gaps, asked = run(G, lambda s: s in mastered)
    assert known == mastered and gaps == set(G.pre) - mastered
    return asked

def test_finds_exact_gaps():
    check({"counting", "addition", "subtraction", "multiplication", "division", "place_value"})

def test_all_known_and_none_known():
    check(set(G.pre))
    check(set())

def test_fewer_questions_than_skills():
    asked = check({"counting", "addition", "place_value"})
    assert len(asked) < len(G.pre)

def test_path_respects_prerequisites():
    path = learning_path(G, {"fractions", "equivalent_fractions", "adding_fractions", "ratios"})
    assert path.index("fractions") < path.index("equivalent_fractions") < path.index("adding_fractions")
    assert path.index("fractions") < path.index("ratios")
