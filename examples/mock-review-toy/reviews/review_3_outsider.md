> **Simulation only.** Model-generated feedback (model names replaced with fictional labels) on a fictional exercise, not a real peer review. Verify any references independently.

# Review

## 1. Summary
The paper claims that when a few-shot prompt contains demonstrations of different labels, the model's answer is determined by which demonstration comes last, and that this happens because the answer position attends most to that demonstration. The evidence is a single SST-2 setup (2 positive and 2 negative demonstrations, all 24 orders, six fictional models), a move-last-to-first intervention, and attention down-scaling in two of the models.

## 2. What interested me most
The size of the effect in Table 1, if it means what it appears to mean. A 93% follow-last rate over orders that end equally often in each label implies that Toy-B-7B's accuracy on these prompts can be at most about 57% (1.5 − 0.93, assuming balanced test labels). That would mean an ordinary-looking balanced 4-shot prompt almost erases the model's reading of the test sentence. I would tell a colleague about that, but I first need to know that the setup is what I think it is (W4).

## 3. Weaknesses, most serious first

**W1. The flip rates do not follow from the paper's own account.**
(a) "Moving the same demonstration from last to first reverses the prediction in most of these cases."
(b) With two demonstrations per label, moving the last one to the front makes the former third demonstration last. Its label differs from the moved one in only 2/3 of orders. A model that always copies the last label should therefore flip about 67% of the time, and an imperfect one less. The table reports 81% (Toy-A-8B), 85% (Toy-C-7B) and 88% (Toy-B-7B). Reaching 88% requires the prediction to flip in many cases where the new last demonstration has the *same* label as before, which is the opposite of "the last example wins". Either the analysis was restricted or defined in a way the package does not state, or something other than the last label drives the answer, or there is an error.
(c) The exact definition and denominator of the flip column, with flip rates split by whether the new last demonstration has the same or the opposite label. I would drop this if flips are high in the opposite-label case and low in the same-label case, and the pooled number reconciles with the table.

**W2. The contrast with count and similarity is never tested.**
(a) "the model's answer is set by the position of the demonstrations, not by how many of them support each label or how similar they are to the test input"
(b) The count is fixed at 2 vs. 2 (and 4 vs. 4 in planned Appendix B), so it cannot have an effect by design. Similarity is neither manipulated nor measured. Half of the headline claim has no evidence.
(c) Ratios of 3:1 and 1:3 (and ideally 6:2), with the minority label placed last. Also a condition where similarity to the test input is varied independently of position. If the last label still wins against a 3:1 majority and against a much more similar earlier demonstration, I would drop this. If not, the claim should become "position breaks ties", which is much weaker.

**W3. The mechanism evidence has no controls.**
(a) "We argue that the cause is recency in attention"
(b) 41% and 47% are given without the shares of the other three demonstrations or of the non-demonstration tokens, and only for "the layers we inspected". Halving attention to the last demonstration could lower follow-last simply because any large perturbation pushes behaviour toward 50%. A large attention share can also accompany the effect without causing it.
(c) The same 0.5 scaling applied to each other demonstration position and to a length-matched non-demonstration span. All layers reported, or a layer-selection rule fixed on held-out inputs. Attention shares for all positions. I would accept the claim if only scaling the last position moves behaviour substantially, and it shifts influence to the new effective "latest" demonstration or to the input, not to noise. Even then I would read it as evidence for two models only.

**W4. I cannot tell what "conflicting" means, and there are no reference baselines.**
(a) "When the examples in a few-shot prompt disagree about how to label an input"
(b) Two positive and two negative examples are what any balanced few-shot sentiment prompt contains. They do not disagree unless they are near-duplicates of the test input, or some are mislabelled, or something else was done. There is also no accuracy, no zero-shot result, and no prompt with agreeing or neutral demonstrations.
(c) A sample prompt, the rule for choosing demonstrations, and per-model accuracy at zero-shot and on these prompts. I would drop this if the construction creates a real conflict, or if these are ordinary prompts and accuracy really does fall as far as the follow-last rates imply.

**W5. The scope is much narrower than the conclusion.**
(a) "conflicting evidence in a prompt is not averaged but resolved by position"
(b) This is one dataset, one binary task and four demonstrations. It says nothing about conflicting evidence in general, such as retrieved documents or contradictory facts. The range is also wide: Toy-D-27B follows the last label only 71% of the time.
(c) Several classification datasets including multi-class ones, more than one template and label wording, and longer prompts. Otherwise, narrow the sentence to what was run.

## 4. Closest prior work
Zhao et al. (2021), which, as described, already reports a bias toward labels near the end of the prompt. Lu et al. (2022) covers large order effects on accuracy. From this package, the new material is the measurement on six recent models, the single-demonstration move, and the attention intervention. The first two look like confirmation of a known bias. To see more, I would need the authors to show one of these:
- the last label overrides a clear majority or a much more similar example (W2);
- a mechanism that survives controls (W3);
- the effect persists after contextual calibration, so it is not the label bias Zhao et al. already correct.

## 5. What I did not understand or had to guess
- "demonstrations disagree about how to label an input": see W4. I guessed it means only that both labels appear.
- "Flips when last demo is moved first": conditional on having followed the last demonstration (as Evidence 2 says), or over all 12,000 prompts?
- "attention mass from the answer token at the layers we inspected": which layers, which heads, what denominator, and is the "answer token" the position that predicts the label?
- "Scaling that attention by 0.5": before or after the softmax, with or without renormalising, and at which layers?
- Whether the models are base or instruction-tuned, and whether the prediction is read from generation or from label-token probabilities.

**Missing from the directory:** the prompt templates, the appendix results (all orders, 8 demonstrations, attention maps) and the real abstracts of the prior work. The two prior-work entries are one-line descriptions written from memory, so my novelty judgement is provisional. The package also labels itself a fictional toy study; I reviewed it as written.

## 6. Reason I would give the area chair for rejection
W1. The main intervention reports flip rates above what "the model copies the last label" can produce under the described design, and nothing in the package explains why. If the authors resolve it, my next concern would be W2.
