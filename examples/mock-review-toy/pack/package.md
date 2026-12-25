# Pre-writing package (toy example for testing a review prompt; the study is fictional)

## Title
The Last Example Wins: Few-Shot Order Decides Which Label a Language Model Copies

## Abstract
When the examples in a few-shot prompt disagree about how to label an input, which one does the model follow? We show that it follows the one placed last. On sentiment classification with deliberately conflicting demonstrations, six fictional models copy the label of the final demonstration in 71–93% of cases, against 50% if position did not matter. Moving the same demonstration from last to first reverses the prediction in most of these cases. We argue that the cause is recency in attention: the final demonstration receives the largest share of attention from the answer position, and reducing that share reduces the effect. The finding means that conflicting evidence in a prompt is not averaged but resolved by position.

## One-page statement of the claim and the evidence
Claim. When few-shot demonstrations conflict, the model's answer is set by the position of the demonstrations, not by how many of them support each label or how similar they are to the test input; the mechanism is attention recency.

Evidence.
1. Phenomenon. SST-2, 4 demonstrations (2 positive, 2 negative), 500 test inputs, all 24 orders. The prediction matches the label of the last demonstration in 71–93% of prompts across six models (Table 1).
2. Reversal. Taking the prompts where the model followed the last demonstration and moving that demonstration to the first slot flips the prediction in 64–88% of them.
3. Mechanism. In two models (Toy-A-8B, Toy-B-7B) the last demonstration receives 41% and 47% of the attention mass from the answer token at the layers we inspected. Scaling that attention by 0.5 lowers the follow-last rate from 88% to 69% and from 93% to 74%.

## Synthetic numbers only — not measurements. Main table (Table 1): follow-last rate, SST-2, 4 conflicting demonstrations, 12,000 prompts per model
| Model | Follows last demo | Flips when last demo is moved first |
|---|---|---|
| Toy-A-8B | 88% | 81% |
| Toy-A-70B | 79% | 70% |
| Toy-B-7B | 93% | 88% |
| Toy-B-72B | 84% | 77% |
| Toy-C-7B | 90% | 85% |
| Toy-D-27B | 71% | 64% |

## Figure 1 (planned)
Left: one prompt with four demonstrations and the model's answer; right: the same prompt with the last demonstration moved to the front and the answer flipped.

## Appendix items (planned)
A. All 24 orders per model. B. Results with 8 demonstrations (4/4). C. Attention maps for the two models. D. Prompt templates.
