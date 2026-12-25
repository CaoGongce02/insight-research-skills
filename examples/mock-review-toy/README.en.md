# Last or most?

A model sees four examples, each labelled A or B. Every time you give it two of each, it picks the last label. You suspect it always follows the last example. A colleague thinks it picks the majority and only uses the last label to break ties.

**Which four labels would you try next, and in what order?**

<details>
<summary>Compare the predictions</summary>

| Order | Follow the last label | Follow the majority, breaking ties with the last label |
| --- | --- | --- |
| ABAB | B | B |
| AABA | A | A |
| AAAB | B | A |
| BBBA | A | B |

Even splitting the examples three to one isn't enough. The minority label has to come last. Only two of the eight possible three-to-one orders separate these rules.

</details>

From the repository root:

```bash
python3 examples/mock-review-toy/compare_rules.py
```

[The script](compare_rules.py) enumerates the predictions of two rules. It doesn't run a model. A real test would also need to account for the example text, template and order.

## How this changes a review

The [fictional draft](pack/package.md) claims that position matters more than frequency. All the conditions in its main table are ties. Before writing another paragraph about position, we need to put the minority label last and compare it with the same examples in a different order.

The [original walkthrough](README.md) includes three historical simulations and a [summary](meta_review.md) in Chinese. The manuscript and its numbers are fictional. The comments came from models in the same family, not independent human reviewers. The prompts have since changed.
