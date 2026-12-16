# Adaptive skill-gap diagnostic and learning path

**An independent proof of concept for Bloomy, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Bloomy. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Bloomy builds AI tutoring that adapts to each learner, so practice targets what a student actually doesn't know yet.

## The problem I think you face

A student who struggles with linear equations often has a gap two or three steps back, in fractions or division. Placement tests that ask about every skill are long and tiring, and tutoring that starts at the topic the student asked about keeps hitting the same hidden gap. The tutor needs to find the root gap fast and then build up from there.

## What this proof of concept does

- Models skills as a prerequisite graph, so mastery of a skill implies mastery of everything it rests on.
- Picks each question to split the remaining unknown skills as evenly as possible, like a binary search over the graph.
- Marks a skill and its prerequisites known on a correct answer, and the skill and everything that depends on it as gaps on a wrong one.
- Outputs a learning path over the gaps in prerequisite order, so the tutor starts at the deepest one.

## How it works

```mermaid
flowchart TD
    G[Skill prerequisite graph] --> U[All skills unknown]
    U --> Q[Pick skill that best splits the unknown region]
    Q --> A{Learner answers correctly?}
    A -->|yes| K[Mark skill + prerequisites known]
    A -->|no| X[Mark skill + dependants as gaps]
    K --> M{Any skill still unknown?}
    X --> M
    M -->|yes| Q
    M -->|no| P[Order gaps by prerequisites]
    P --> L[Learning path for the tutor]
```

## Architecture

```mermaid
flowchart LR
    CUR[(Curriculum graph)] --> DIAG[diagnostic.run]
    ITEM[Question bank per skill] --> DIAG
    STU[Student answers] --> DIAG
    DIAG --> PATH[learning_path]
    PATH --> TUTOR[AI tutor sessions]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (4 passed)
```

## Demo output

```text
Questions asked: 5 of 13 skills -> fractions, multiplication, division, decimals, place_value
Known: addition, counting, division, multiplication, place_value, subtraction
Gaps:  adding_fractions, decimals, equivalent_fractions, fractions, linear_equations, percentages, ratios

Learning path:
  1. fractions
  2. equivalent_fractions
  3. adding_fractions
  4. decimals
  5. linear_equations
  6. ratios
  7. percentages
```

## What's in the repo

| File | What it does |
|---|---|
| `diagnostic.py` | Prerequisite graph, adaptive question choice and learning path |
| `data/math_skills.json` | A 13-skill maths graph |
| `demo.py` | Diagnoses a mock learner and prints the path |
| `tests/` | Tests that the diagnostic finds exact gaps in fewer questions |

## What I inferred, and the limits

I inferred this from Bloomy's public description of adaptive AI tutoring. I don't know how you model skills or mastery; one question per skill stands in for a proper mastery estimate with several items and some tolerance for slips.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
