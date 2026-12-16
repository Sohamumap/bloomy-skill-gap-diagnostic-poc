import json
from diagnostic import Graph, run, learning_path
g = Graph(json.load(open("data/math_skills.json")))
# Mock learner: has mastered everything up to division, but not fractions or decimals
mastered = {"counting", "addition", "subtraction", "multiplication", "division", "place_value"}
known, gaps, asked = run(g, lambda s: s in mastered)
print(f"Questions asked: {len(asked)} of {len(g.pre)} skills -> {', '.join(asked)}")
print("Known:", ", ".join(sorted(known)))
print("Gaps: ", ", ".join(sorted(gaps)))
print("\nLearning path:")
for i, s in enumerate(learning_path(g, gaps), 1):
    print(f"  {i}. {s}")
