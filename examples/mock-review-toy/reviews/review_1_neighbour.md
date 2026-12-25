> **Simulation only.** Model-generated feedback (model names replaced with fictional labels) on a fictional exercise, not a real peer review. Verify any references independently.

# Review: "The Last Example Wins: Few-Shot Order Decides Which Label a Language Model Copies"

*package.md labels the study a fictional toy example; I reviewed it as if it were a real submission. Points that rest on my own memory of a prior paper are marked.*

## 1. Summary

The paper claims that when few-shot demonstrations disagree, a model's answer is set by the position of the demonstrations, not by label counts or similarity to the test input, and that attention recency is the cause. The evidence is SST-2 with four demonstrations (two per label) in all 24 orders. Six open-weight models match the last demonstration's label in 71–93% of prompts, and moving that demonstration to the front flips 64–88% of those predictions. In two 7–8B models, halving attention to the last demonstration lowers the follow-last rate from 88% to 69% and from 93% to 74%.

## 2. What interested me most

The attention intervention. Halving the last demonstration's attention removes about half of the above-chance effect in both models (38 to 19 points, and 43 to 24 points). If that held as a dose-response curve with proper controls, it would be new to me. The follow-last rate itself I would not mention to a colleague, because I already believe it.

## 3. Weaknesses, most serious first

### W1. The part of the claim that goes beyond known recency bias is not tested

**(a) Claim:** "the model's answer is set by the position of the demonstrations, not by how many of them support each label or how similar they are to the test input"

**(b) Why the evidence does not settle it:**
- **Count is never varied.** Every prompt is 2/2, and the planned appendix is 4/4. A balanced design removes count as a factor, so it cannot show that position beats it.
- **Similarity is never measured.** The package reports no similarity variable.
- **What remains is known.** Without these two comparisons, the result is that labels near the end of the prompt are favoured. The package's own description of Zhao et al. (2021) already says this.

**(c) What would satisfy me:**
- **Count:** 3/1 and 7/1 prompts with the minority label last. I would drop this half if the model still follows the last demonstration well above 50% in most models.
- **Similarity:** a regression or matched design crossing position with test-input similarity, including cases where the most similar demonstration is not last. I would drop this half if position clearly dominates.
- **Calibration:** the follow-last rate after contextual calibration. If calibration removes the effect, this is the known label bias. If a large effect survives, that is a real contribution.

### W2. Table 1 does not appear to be consistent with the described design

**(a) Claim:** "moving that demonstration to the first slot flips the prediction in 64–88% of them"

**(b) Why the evidence does not settle it:**
- **There is a ceiling on the flip rate.** With 2/2 labels and all 24 orders, moving the last demonstration to the front leaves a new last demonstration with the same label in 8 of 24 orders. A flip in those orders requires a prompt where the model does not follow the last demonstration. For a follow-last rate *f*, the flip rate therefore cannot exceed (2/3 + 1 − *f*)/*f*.
- **One row breaks it and another sits on it.** For Toy-B-7B (*f* = 93%) the ceiling is about 79%, or 80% allowing for rounding, but the table reports 88%. For Toy-C-7B the ceiling is about 85%, and the table reports 85%.
- **The other rows look high.** If the follow-last rate were the same in every order, I would expect flip rates of about 57–64%. All six models are above that.
- **The move is confounded.** It also puts a different demonstration last, so a flip may reflect the new last item and not the loss of the old one.

**(c) What would satisfy me:** the exact denominator and procedure, plus flip rates split by whether the new last demonstration has the same or the opposite label. I would drop the point if the numbers reconcile, for example because only opposite-label cases were counted, and the text says so.

### W3. "Conflict" is undefined, and accuracy is missing

**(a) Claim:** "When the examples in a few-shot prompt disagree about how to label an input, which one does the model follow?"

**(b) Why the evidence does not settle it:**
- **2/2 is not a conflict in itself.** Two positive reviews labelled positive and two negative reviews labelled negative make an ordinary balanced prompt. A conflict needs something more, such as one input shown with both labels, or flipped labels.
- **The numbers imply poor accuracy.** Each input is seen equally often with each label last, so accuracy against gold labels cannot exceed 150% minus the follow-last rate. That gives at most 57% for Toy-B-7B, 71% for Toy-A-70B and 79% for Toy-D-27B. This is surprisingly low for SST-2 if the prompts are ordinary.
- **The alternative explanation is the setup.** The models may be ignoring the test input because the demonstrations are uninformative or the template is broken.

**(c) What would satisfy me:** a definition with one full prompt, zero-shot accuracy, accuracy in the reported setting, and the follow-last rate for ordinary correctly labelled 2/2 prompts. I would drop the point if the models do SST-2 well in the ordinary setting and the effect appears specifically when conflict is introduced.

### W4. The intervention does not isolate recency as the cause

**(a) Claim:** "the mechanism is attention recency"

**(b) Why the evidence does not settle it:**
- **There is no control.** Reducing attention to any demonstration the model uses should reduce its influence. This shows that the last demonstration is read, not that recency is why it wins.
- **Much of the effect survives.** Follow-last is still 69% and 74% after scaling.
- **The 41% and 47% shares are hard to interpret.** The package gives no shares for the other three demonstrations, the test input or the instruction, and does not say how layers were chosen.
- **Coverage is narrow.** Only two 7–8B models were tested, both with high follow-last rates.

**(c) What would satisfy me:**
- The same scaling applied to demonstrations 1–3 and to a non-demonstration span of equal attention mass.
- A dose-response curve over several scaling factors.
- A manipulation of distance that keeps order fixed, such as filler text before the test input.
- One large model and Toy-D-27B.

I would accept the mechanism if only the last-slot intervention moves the rate substantially and added distance weakens the effect.

### W5. "Not averaged" does not follow from hard predictions

**(a) Claim:** "conflicting evidence in a prompt is not averaged but resolved by position"

**(b) Why the evidence does not settle it:** a position-weighted average with a large weight on the last slot gives the same predicted labels. Follow-last rates cannot separate weighted averaging from winner-take-all.

**(c) What would satisfy me:** label log-odds for each of the six label patterns, which the 24 orders already provide. If the log-odds depend only on the last label and not on slots 1–3, I would accept the claim. If PPNN and NPPN differ, the evidence is being averaged with weights and the sentence should change.

### W6. One binary dataset supports a claim about language models in general

**(a) Claim:** "Few-Shot Order Decides Which Label a Language Model Copies"

**(b) Why the evidence does not settle it:**
- All reported results are SST-2 with two labels and four demonstrations.
- The number of distinct demonstration sets is not given. If one set of four was used throughout, the 12,000 prompts per model say little about variation across demonstrations.
- There are no confidence intervals.

**(c) What would satisfy me:** at least one multi-class task and one non-sentiment task, many sampled demonstration sets, the 8-shot results, and intervals clustered by input and demonstration set. The effect should hold clearly on each task.

## 4. Closest prior work

I would name **Zhao et al. (2021), "Calibrate Before Use."** According to the package, it already reports bias toward labels near the end of the prompt and toward the majority label.

*From memory, not the package:* that paper also reports SST-2 prompts where a single final negative example outweighs three positive ones. If so, even the position-over-count result has a precedent, and the authors should check this before writing.

Three things look new:
- Measurement over all 24 orders on newer models, up to 72B. This is an update more than a new finding.
- The per-item move-to-front test, if W2 is resolved.
- The attention intervention, which is the only part that could carry a novelty claim.

To make the difference visible, the authors would have to show a follow-last effect that survives calibration, or a controlled mechanism that explains the known bias. Lu et al. (2022) is less close: as described, it concerns the effect of order on accuracy and how to select good orders.

## 5. What I did not understand or had to guess

- **"deliberately conflicting demonstrations"**: I could not tell what makes them conflict.
- **"500 test inputs, all 24 orders"**: is there one demonstration set, or one per input?
- **"moving that demonstration to the first slot"**: do the others shift back, or do the first and last swap? The W2 ceiling holds either way.
- **"at the layers we inspected"**: which layers, chosen how, and averaged over which heads?
- **"Scaling that attention by 0.5"**: before or after softmax, renormalised or not, and at which layers?
- **"six fictional models"**: base or instruction-tuned?
- **"Follows last demo"**: how are outputs that are neither label counted?

**Missing from the package:**
- The appendix contents, including the 8-demonstration results and the prompt templates.
- Any accuracy figures.
- The actual abstracts of the prior papers. The file says its entries are one-line descriptions written from memory, so my novelty reading is limited by that.

## 6. The reason I would give the area chair

**W1.** The claim that separates this paper from Zhao et al. (2021) is that position beats label count and similarity, and neither factor is varied in the evidence shown. What is tested is recency bias, which is already known.
