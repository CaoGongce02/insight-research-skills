> **Simulation only.** Model-generated feedback (model names replaced with fictional labels) on a fictional exercise, not a real peer review. Verify any references independently.

# Meta-review: "The Last Example Wins"

**What I did not have:** the paper itself, any author response or reviewer discussion, reviewer scores, and the appendix contents (`package.md` lists only planned headings). `closest_prior_work.md` holds one-line descriptions "written from memory", not abstracts, so every novelty judgement below is provisional. The package also calls the study fictional; I treat it as a real submission, as the reviewers did.

## 1. What the paper claims

When a few-shot prompt contains examples with different labels, the model does not weigh them; it gives the label of whichever example comes last. The authors say position overrides both how many examples support each label and how similar they are to the test input. They attribute this to the answer position attending most to the final example. The evidence:
- **Follow-last rate:** 71–93% across six fictional models on SST-2, with two examples per label in all 24 orders.
- **Move-to-front test:** moving the last example first flips 64–88% of the predictions that had followed it.
- **Attention scaling:** in two models, halving attention to the last example lowers the follow-last rate by 19 points.

## 2. Strengths, and what interests me most

No reviewer lists strengths outright, and their interest is conditional. They converge on two things:
- **Effect size:** it is striking if it means what it seems to mean (R2, R3).
- **New material:** all three count the attention intervention as new. R1 thinks it is the only part that could carry a novelty claim.

**What interests me most** is a consequence of Table 1 that R3 states best. If Toy-B-7B follows the last label 93% of the time over balanced orders, its accuracy on these prompts cannot exceed 57%. An ordinary-looking prompt would then nearly erase the test sentence.

The authors do not lead with this. They lead with "the last one wins", which is close to known recency bias, and they never report accuracy.

One pattern no reviewer mentions: in both families the larger model follows the last example less, by 9 points each (Toy-A 88→79, Toy-B 93→84). Two pairs are not a trend, but the mechanism was tested only on the smaller model of each pair.

## 3. The points that decide the outcome, in order

**1. The part of the claim that goes beyond known recency bias is untested.**
- **Raised by:** all three (R1 W1; R2 W3 and W6; R3 W2).
- **Repeat it?** Yes, first. Label count is fixed at 2/2 (4/4 in the planned appendix), and similarity is never measured. What remains is a preference for labels near the end of the prompt, which the package's own description attributes to Zhao et al. (2021).
- **Resolvable?** Yes, by new results. Narrowing the claim to balanced prompts would make it accurate but leave little that is new.
    - Count and calibration need new runs.
    - Similarity may not: each example is already last in 6 of the 24 orders, so the authors can check which label wins when the last and the most similar examples disagree.
- **Not repeated as fact:** R1 recalls that Zhao et al. already show one final negative example outweighing three positives. R1 marks this as memory, and nothing here confirms it. It must be checked in the paper, because it would remove much of the novelty of a 3:1 result.

**2. The flip rates do not fit the described experiment.**
- **Raised by:** all three (R2 W1 and R3 W1 as their main reason; R1 W2).
- **Repeat it?** Yes, in stronger form. I checked the ceiling by enumeration, assuming deterministic predictions:

| Reading of "moved first" | Rows above the maximum possible flip rate |
|---|---|
| Other examples shift back | Toy-B-7B (88% vs 72%), Toy-C-7B (85% vs 74%), Toy-A-8B (81% vs 76%) |
| First and last swap | Toy-B-7B only (88% vs 79%) |

- **Resolvable?** Yes, probably without new experiments. Every flip rate sits 5–9 points below that model's follow-last rate. That is roughly what one would see if only orders where the new last example has the opposite label were counted. This is my inference; the authors must say what they did.
- **Why it is second:** R2 and R3 put it first. I do not, because point 1 remains even if the numbers reconcile. If they turn out to be an error, this becomes the first point.

**3. "Conflicting" is undefined and there is no accuracy.**
- **Raised by:** all three (R1 W3, R2 W2, R3 W4).
- **Repeat it?** Yes. Two positive and two negative reviews make a normal balanced prompt. The implied accuracy ceilings (57–79%) suggest either a remarkable finding or a broken template, parser or label assignment.
- **Resolvable?** Yes: one full prompt, accuracy from the existing outputs, and small control runs. A good answer would strengthen the paper more than any other item here.

**4. The causal claim about attention has no control.**
- **Raised by:** all three (R1 W4, R2 W4, R3 W3).
- **Repeat it?** Yes. Halving attention to any example might weaken its influence, and follow-last is still 69% and 74% afterwards.
- **Resolvable?** Yes, by new results, or by softening "the cause" to "contributes". I would not require R2's sweep of all layers in all six models.

**5. The conclusion is broader than the evidence.**
- **Raised by:** all three on scope (R1 W6, R2 W5, R3 W5); R1 alone (W5) on "not averaged".
- **Repeat it?** Yes to both. A weighted average with a heavy last slot would produce the same hard predictions.
- **Resolvable?** Mostly scope and positioning. More tasks are needed for the title's claim about "a Language Model". I would not require R2's test on conflicting facts; removing the general sentence is enough.

## 4. The final version must include

**From existing runs**
1. The exact move procedure, which orders were counted, raw counts, and flip rates split by whether the new last example has the same or the opposite label.
2. Accuracy for every model in the reported setting, and the rate of outputs that are neither label.
3. Follow-last rate and label log-odds for each of the six label patterns. If slots 1–3 matter, delete "not averaged".
4. The similarity analysis from point 1, or removal of the similarity claim.
5. The number of demonstration sets and how they were chosen, with confidence intervals clustered by input and demonstration set.

**From new runs**

6. 3:1 and 7:1 prompts with the minority label last.
7. Follow-last rate and accuracy after contextual calibration.
8. Zero-shot accuracy, and accuracy with ordinary, correctly labelled examples, under the same template and parser.
9. The same attention scaling applied to each other example and to a length-matched non-example span, at several strengths, with at least one large model added.
10. At least one multi-class task and one non-sentiment task, and a second template.

**In the text**

11. A definition of "conflicting" with one complete prompt in the main paper. If labels were altered, say so in the abstract.
12. Attention shares for all positions, the layer-selection rule, head aggregation, and whether scaling is applied before or after softmax and renormalised.
13. Whether models are base or instruction-tuned, and how predictions are read.
14. A direct statement of what is new relative to Zhao et al. (2021), based on the paper itself.
15. A final claim limited to few-shot label conflicts, unless broader evidence is added.

## 5. Said to be missing, but in the package

Only one item clearly qualifies, and only in part.

- **The denominator of the flip rate.** R3 asks whether it is conditional on having followed the last example or over all 12,000 prompts; R1 asks for "the exact denominator". Evidence item 2 says: "Taking the prompts where the model followed the last demonstration and moving that demonstration to the first slot flips the prediction in 64–88% of them." So it is conditional.
    - **Why it was unclear:** R3 did see this sentence and cites it. The likely cause is Table 1, whose caption says "12,000 prompts per model" over both columns without stating the condition.
    - **What is still missing:** whether some orders were excluded, which is what point 2 turns on.

Two near misses, where the reviewers' requests still stand:

- **Attention to the other examples.** All three say these shares are not given. The abstract does give a ranking: "the final demonstration receives the largest share of attention from the answer position". It gives no numbers, and the reviewers were probably looking at Evidence item 3, which has only the 41% and 47%.
- **Prompt templates.** R2 lists them as missing without noting that they are planned: "D. Prompt templates." Only the heading exists, so R2 could not have used it.

The other gaps the reviewers list are real: accuracy, demonstration selection, layer choice, scaling details, uncertainty and the appendix results.
