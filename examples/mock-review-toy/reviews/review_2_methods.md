> **Simulation only.** Model-generated feedback (model names replaced with fictional labels) on a fictional exercise, not a real peer review. Verify any references independently.

# Review

I treated the package as a real submission. My prior-work comparison relies on the one-line descriptions provided, which say they were written from memory.

## 1. Summary

The paper claims that when few-shot demonstrations carry mixed labels, the model's answer is set by whichever demonstration comes last, because of recency in attention. The evidence is a follow-last rate of 71–93% on SST-2 across six models, a flip rate of 64–88% when the last demonstration is moved to the front, and, in two models, a drop in follow-last when attention to that demonstration is halved.

## 2. What interested me most

The size of the effect. If a 7B model really copies the last label 93% of the time on SST-2, it is almost ignoring the test sentence, which would be worth telling a colleague. For the reasons below, I do not yet believe the number means what the paper says it means.

## 3. Weaknesses, most serious first

### W1. The reversal numbers do not fit the paper's own account

**(a)** "Moving the same demonstration from last to first reverses the prediction in most of these cases."

**(b)** With two positive and two negative demonstrations, moving the last one (label L) to the front makes the former third demonstration last. Across the 24 orders, that one has the opposite label in 2/3 of cases and label L in 1/3. If the last demonstration decides the answer, flips should occur mainly in the first group, so the flip rate should be at most about two thirds (about 64% for a follow-last rate of 93%).

Table 1 reports 88% for Toy-B-7B. Even if every case in the first group flipped, at least 64% of the second group must also have flipped, *away from the label of the new last demonstration*. Toy-A-8B (81%), Toy-C-7B (85%) and Toy-B-72B (77%) also exceed two thirds.

This assumes the other three demonstrations keep their relative order and that the conditioning set is spread roughly evenly over orders. So either the procedure differs from the description, something is wrong in the computation, or something other than the last label drives the answer.

**(c)** An exact definition of the move, and flip rates split by whether the new last demonstration has the same or the opposite label. The claim predicts few flips in the "same" group and many in the "opposite" group. I also need the raw counts. If the authors only used orders where the third label differs, they must say so.

### W2. The task may be broken, and "conflicting" is never defined

**(a)** "When the examples in a few-shot prompt disagree about how to label an input, which one does the model follow?"

**(b)** Two positive and two negative examples of different sentences is an ordinary balanced prompt. Nothing in it disagrees about how to label the test input. Across all 24 orders the last label matches the gold label exactly half the time, so for binary outputs accuracy cannot exceed 1.5 minus the follow-last rate. That is at most 57% for Toy-B-7B, 62% for Toy-A-8B and 79% even for Toy-D-27B.

These models should do far better than this on SST-2. Possible explanations include flipped or ambiguous demonstration labels, a template that invites copying the last label, or a scoring or parsing error. If the demonstrations were deliberately mislabelled, the finding concerns corrupted prompts and should say so.

**(c)** The prompts verbatim; how the conflict is constructed; zero-shot accuracy and accuracy with consistent, correctly labelled demonstrations under the same template and parser; and the rate of outputs that are neither label. High accuracy in those controls, falling to chance only under the conflict manipulation, would satisfy me.

### W3. Count and similarity are ruled out without being varied

**(a)** "the model's answer is set by the position of the demonstrations, not by how many of them support each label or how similar they are to the test input"

**(b)** The label count is fixed at 2/2, and the planned 4/4 appendix is also balanced. No experiment manipulates or analyses similarity. Neither half of the "not" clause is tested.

**(c)** Unbalanced prompts (3:1, 7:1) with the minority label last, and prompts where the most similar demonstration is placed first with the opposite label to the last one. Follow-last staying high in both would support the claim. Otherwise the claim should be limited to balanced prompts.

### W4. The attention evidence does not establish a cause

**(a)** "the cause is recency in attention … reducing that share reduces the effect"

**(b)**
- There is no control intervention. Halving attention to *any* demonstration, or to an equally long span, might weaken whatever the model is doing.
- Shares for the other three demonstrations are not reported. It is also unclear whether 41% and 47% are fractions of all attention or of demonstration attention.
- The layers are "the layers we inspected", with no selection rule.
- After halving, follow-last is still 69% and 74%, well above 50%.
- Only two of the six models were tested, both with high follow-last rates.

**(c)** The same scaling applied to each other position and to a length-matched non-demonstration span; a sweep over all layers and several scaling factors; accuracy under intervention; and all six models. A large effect specific to the last position would support "attention to the last demonstration contributes". It would still not support "the cause".

### W5. The scope is much narrower than the conclusion

**(a)** "conflicting evidence in a prompt is not averaged but resolved by position"

**(b)** There is one binary dataset, one demonstration count in the main results, and only few-shot labels as "evidence". Nothing covers conflicting facts or documents. The title's "Few-Shot Order Decides" has the same problem.

**(c)** Several datasets, including multi-class ones, with more demonstrations and more than one template and label wording. Testing conflicting facts in context would be needed to keep the general sentence; otherwise drop it.

### W6. No baseline from prior work

**(a)** "We show that it follows the one placed last."

**(b)** Recency bias toward labels is already reported, with a correction (contextual calibration). The paper does not say whether that correction removes the effect.

**(c)** Follow-last rate and accuracy with contextual calibration. Survival of the effect after calibration would be a real new result. Its removal would suggest this is the known label bias.

## 4. Closest prior work

Zhao et al. (2021), which already reports that predictions lean toward labels near the end of the prompt. Lu et al. (2022) already shows that order strongly affects performance.

What appears new is a follow-last measure over all 24 orders on recent models, and an attention-scaling intervention. To see a clear advance, I would need the authors to show something label-recency calibration does not explain, such as dominance over a 7:1 majority (W3), survival after calibration (W6), or a position-specific mechanism (W4).

## 5. What I did not understand or had to guess

- **"deliberately conflicting demonstrations"**: I could not tell what conflicts with what.
- **"Moving the same demonstration from last to first"**: I assumed the other three shift back one place in the same order.
- **"the layers we inspected"**: which layers, how many, and how were heads aggregated?
- **"Scaling that attention by 0.5"**: before or after the softmax, with or without renormalisation, and at which layers?
- **"12,000 prompts per model"**: this is 500 inputs × 24 orders. Were the four demonstrations the same for every input? If so, the result may depend on those four sentences.
- **Uncertainty**: none is reported. Prompts sharing an input or a demonstration set are not independent.

**Missing from the package:** prompt templates, demonstration selection, the decoding or scoring rule, accuracy figures and the full prior papers.

## 6. Reason I would give the area chair for rejection

W1. The reversal rates for four of the six models are higher than "the last demonstration decides" can produce under the experiment as described, so one of the two main behavioural results is either mis-described or wrong. W2 should be answered alongside it, since both may come from the same problem in how the prompts were built or scored.
