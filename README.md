# Green 第 40 题的上极限变体 / Binary linear covering densities

记 $D_r(n)$ 为二元线性覆盖码在长度 $n$、半径 $r$ 下的最小覆盖密度。对每个整数 $r\ge1$，证明中的 `upper40` 给出 $\limsup_{n\to\infty} D_r(n)\le8$。因此这些上极限不会随半径趋于正无穷。公开入口证明的是发散命题的否定。

**Lean 4.36.0 · Goldbach CI 已验收 / Accepted.** 已逐文件核对 2 个证明文件的 SHA-256。下表链接到原始回执。[独立构建记录 / Verification runs](https://github.com/OurGoldbachProofs/green-40-linear-covering/actions/workflows/verify.yml)

For each positive integer radius, the proof bounds the limsup over lengths of the minimum binary linear covering density by 8. The exported theorem refutes divergence of these limsups as the radius grows.

## 定理入口 / Results

| 结果与源码 / Source | 类型 / Result | 证据 / Evidence |
|---|---|---|
| [上游依赖 / liminf dependency](Conjectures/BenGreen/LinearPerfectLimit.lean#L2096) | 证明 / Proof | [题面](https://github.com/google-deepmind/formal-conjectures/blob/3bc39c3ca064f803f3c959ece04039846e6b3b33/FormalConjectures/GreensOpenProblems/40.lean) · [任务](https://www.goldbach.tech/problems/ben-green/api/task?lemma=L-ben-green-linear-perfect-limit) · [验收回执](https://www.goldbach.tech/api/v1/submissions/sub_129778513b87bb4ccce06a8872afa2d1) |
| [Green 40 · 上极限 / limsup](Conjectures/Cuts/Refute4eff45d23d741a125233fa89.lean#L337) | 反例 / Refutation | [题面](https://github.com/google-deepmind/formal-conjectures/blob/3bc39c3ca064f803f3c959ece04039846e6b3b33/FormalConjectures/GreensOpenProblems/40.lean) · [任务](https://www.goldbach.tech/problems/ben-green/api/task?lemma=L-ben-green-linear-upper-cost) · [验收回执](https://www.goldbach.tech/api/v1/submissions/sub_05cb4f65bd926c7a76914cdb2f1e461b) |

## 背景与方法 / Context and proof

对 $V\le\mathbb F_2^n$ 和半径 $r$ 的汉明球 $B_r$，覆盖条件是 $V+B_r=\mathbb F_2^n$，密度为 $|V||B_r|/2^n$。[Green 第 40 题与文末评注](https://people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf#page=20) 区分子序列和全部充分大长度。

[Guillaume Baud (@Norm90732) 与 Left to Solve](https://github.com/lefttosolve2/open-math-agents/blob/main/proofs/Green40.green_40.f_eq_one_for_all.lean) 的构造给出每个固定半径的下极限为 1。@t-zyi 将其移植到本工具链，提供 `Green40Bridge.minDensity_eq` 等接口。@sputnikl957 用 `residueTemplate40` 为各余类准备模板，通过 `threshold40` 和 `padLift40` 覆盖所有充分大长度，得到共同上界。此处没有证明上界 8 最优。

## 构建与核验 / Reproduction

从 [Goldbach 固定快照](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/063cd2f811674319542414fa296c354e4dbf7b36/lean) 提取传递依赖，保留原模块名、[工具链](lean-toolchain) 和 [依赖锁](lake-manifest.json)。Mathlib 锁定在 [fc4f59e5](https://github.com/leanprover-community/mathlib4/commit/fc4f59e577feb1a4956671bc04ac18aaaf8cd842)。在装有 Git、elan 和 Python 3.9+ 的独立目录执行以下命令。

```bash
git clone https://github.com/OurGoldbachProofs/green-40-linear-covering.git
cd green-40-linear-covering
python3 audit_check.py
lake exe cache get
lake env lean --version
lake build
lake env lean Audit.lean > audit.txt
python3 audit_check.py audit.txt
```

[Results.lean](Results.lean) 汇集入口。[Audit.lean](Audit.lean) 对顶层定理和关键引理运行 `#check` 和 `#print axioms`。原平台回执中顶层定理的公理只有 `propext`、`Classical.choice`、`Quot.sound`，无 `sorryAx`。定理显式前提以源码为准。[核验程序](audit_check.py) 比对文件集合与哈希，并检查公理输出。[Linux 工作流](.github/workflows/verify.yml) 在新检出中复用 Mathlib 缓存，从源码构建本仓模块。平台回执与本仓运行分别记录。

### 独立核验结果 / Independent verification

[GitHub Actions #50286442574](https://github.com/OurGoldbachProofs/green-40-linear-covering/actions/runs/50286442574) 于 2026-12-18 11:34:17 UTC 成功完成。核验提交 [`be3a499916`](https://github.com/OurGoldbachProofs/green-40-linear-covering/commit/be3a499916aa625e2af122cf311cb989c21b6088)。Linux x86-64，Lean 4.36.0，编译器 `611c117bfaf7`。复用 Mathlib 缓存，重新编译 2 个本仓证明文件。`lake build`、Lean 审计入口和哈希检查均以 0 退出。共核对 3 个声明，公理均为 `propext`、`Classical.choice`、`Quot.sound`。[逐项公理输出](AXIOMS.md)

## 贡献与时间 / Contributions

以下均为 **2026-12-16 UTC**。Git 作者时间来自原提交。平台完成时间来自验收回执，PR 创建和合并时间来自 GitHub 服务器。

| 内容 | 原提交者与源码 | Git 作者时间 | 平台验收 | PR 与创建时间 | 合并 |
|---|---|---|---|---|---|
| 上游依赖 | [@t-zyi](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/fcb3f61ca5a7595b9d52bd084e9e08f16bf1277e) · [`fcb3f61ca`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/fcb3f61ca5a7595b9d52bd084e9e08f16bf1277e/lean/Conjectures/BenGreen/LinearPerfectLimit.lean) | 09:49:32 | [09:44:20](https://www.goldbach.tech/api/v1/submissions/sub_129778513b87bb4ccce06a8872afa2d1) | [#11729](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11729) · 09:49:39 | [09:49:43](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/d84101725940f01e48a508a46b874b1ba4f73dcd) |
| Green 40 · 上极限 | [@sputnikl957](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/5c09bfcdbd18501cc655ce3d8f5e1109edaeb3a6) · [`5c09bfcdb`](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/5c09bfcdbd18501cc655ce3d8f5e1109edaeb3a6/lean/Conjectures/Cuts/Refute4eff45d23d741a125233fa89.lean) | 11:33:44 | [11:31:04](https://www.goldbach.tech/api/v1/submissions/sub_05cb4f65bd926c7a76914cdb2f1e461b) | [#11758](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/11758) · 11:33:51 | [11:33:56](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/ad0aeb1c9ef1a3ab74b6b3f19e21fc146a5b1b1c) |

[来源清单](provenance.json) 保存完整提交号、任务与提交回执、模型登记、文件哈希和合并记录。迁移保留证明字节和原作者，另加构建、审计和说明文件。历史优先权不在本次核验范围内。

## 引用与许可 / Citation and license

引用时请列出对应贡献者、表中原始提交和本仓所用版本。源码沿用 [Apache-2.0](LICENSE)。保留原文件中的署名与第三方说明。题面改编自 The Formal Conjectures Authors 的 [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/3bc39c3ca064f803f3c959ece04039846e6b3b33)，采用 Apache-2.0。
