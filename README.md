# AI 营养助手 · 三餐与补剂综合评估

**两瓶补剂里都有维生素 D，一天到底吃了多少？**

我想要一个能听懂日常描述、也会认真看瓶身小字的助手。把今天吃过的饭、手头的补剂和想改善的问题告诉它，它会对照标签、合计重复成分，提示还需要核实的地方。晚上再补一句今天做了什么运动，就可以一起回看全天的营养摄入。

[下载 Skill](https://github.com/yuheng340/nutrition-evidence/archive/refs/heads/main.zip) · [查看工作流程](SKILL.md) · [查询来源](references/research.md)

## 试着这样问

> 早上吃了一个鸡蛋、两片吐司，喝了一杯牛奶。今晚要打球，先帮我记下早餐。

> 这是两瓶营养品的背标。我只吃了第一瓶，第二瓶还在考虑。帮我看看哪些成分重复了。

> 晚饭吃了一碗米饭和半盘牛肉，打了一小时网球。结合前面说过的早餐和午餐，今天蛋白质和碳水大概够吗？

可以分几次说，也可以随时更正。遇到每份和每粒单位不同、配方版本不清或食物分量模糊的情况，助手会标出假设，必要时再追问。

## 在 Codex 里使用

1. [下载仓库 ZIP](https://github.com/yuheng340/nutrition-evidence/archive/refs/heads/main.zip) 并解压。将包含 `SKILL.md` 的文件夹改名为 `nutrition-evidence`，保留内部目录。
2. 将整个文件夹放进项目的 `.agents/skills/` 下，确认文件路径为 `.agents/skills/nutrition-evidence/SKILL.md`。已有同名版本时先备份自己的修改。
3. 在该项目中打开 Codex，输入 `$nutrition-evidence` 和你的问题。如果没有识别到，重启 Codex 后重试。

也可以让支持 Skills 的助手从本仓库根目录安装。计算脚本需要 Python 3，在线查询还需要 curl 和网络连接。详见 [Codex Skills 文档](https://developers.openai.com/codex/skills/)。

## V2.0 里有什么

| 想做的事 | 从哪里看 |
| --- | --- |
| 记录三餐，区分普通日和运动日 | [日常记录](references/daily.md) · [能量估算](scripts/energy.py) |
| 区分买了、打算吃和实际吃了多少 | [个人评估流程](references/assessment.md) · [常见产品](references/products.md) |
| 核对成分重复、搭配和潜在用药冲突 | [核查规则](references/interactions.md) · [合并与初筛](scripts/supplements.py) |
| 了解研究证据和局限 | [益生菌](references/probiotics.md) · [维生素 B 族与 D](references/vitamins.md) · [抗糖与抗氧化](references/glycation.md) |

## 使用边界

这是一套供 AI 助手使用的工作流程和工具。估算存在误差，风险核查也无法覆盖所有配方和用药情况。它不能替代诊断、处方或专业用药建议。涉及药物调整，请和医生或药师核实。

上传标签照片前请遮住个人信息。请勿将病历、用药记录或私人照片提交到公开仓库或 Issues。在线查询只使用公开的产品名、成分、研究关键词或标签编号。资料按需检索，未配置后台监测。
