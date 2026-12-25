# 一条有用的意见 / Contributing

我最想知道的是，哪条建议让你改了主意，哪条反倒耽误了你的时间。用一个编的小例子就能说清楚的话，欢迎[告诉我](https://github.com/CaoGongce02/insight-research-skills/issues/new/choose)。

准备提修改时，讲清楚这句话会让研究者或模型做出什么不同的选择。能删掉一条过时的指令也很好。改脚本请附一个能复现问题的小测试。

这里是公开仓库，请不要贴未公开的研究、真实评审、对话记录、个人信息或密钥。只提交有权公开的材料。

## English

Which instruction changed your mind? Which wasted your time? [An issue](https://github.com/CaoGongce02/insight-research-skills/issues/new/choose) with a made-up example is enough.

For a change to a skill, show the decision that would come out differently. Removing a stale instruction is welcome. For code changes, include a small test. Keep unpublished research, real reviews, chats, personal information and credentials out of public issues and commits. Share only material you have the right to distribute.

## 离线测试 / Offline tests

```bash
python3 -B -m unittest discover -s tests -v
```

测试只在临时目录里试装，不调用模型。 / Install tests use temporary homes. No model calls.
