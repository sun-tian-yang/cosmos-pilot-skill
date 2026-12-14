# Cosmos Pilot

**面向宇宙学研究的人机协作科研技能**

[English](README.md) · [研究规程](skills/cosmos-pilot/references/detailed-research-protocol.md) · [复核工具说明](docs/evidence.md) · [引用信息](CITATION.cff) · [MIT 许可证](LICENSE)

Cosmos Pilot 可在 Codex 等支持技能的智能体中使用。研究者与智能体共同确定科学问题和物理对照。智能体利用现有工具查阅文献和代码，复现有关计算，在授权范围内开展分析。研究者根据计算结果判断物理解释是否成立，并决定是否调整研究方案。

## 安装与使用

下载[发行包](https://github.com/sun-tian-yang/cosmos-pilot-skill/releases/latest)或克隆仓库。使用 Python 3.10 或更高版本，在仓库根目录检查并安装。

```bash
git clone https://github.com/sun-tian-yang/cosmos-pilot-skill.git
cd cosmos-pilot-skill
python scripts/install_skill.py --check
python scripts/install_skill.py
```

默认安装位置是 `~/.codex/skills/cosmos-pilot`。如果设置了 `CODEX_HOME`，安装程序会使用其下的 `skills` 目录。可用 `--target` 指定技能父目录。已有同名技能时，安装程序会停止并保留原文件。也可以手动复制整个 [cosmos-pilot](skills/cosmos-pilot) 目录。

打开科研工作目录，新建对话后调用技能。若没有识别到技能，重启宿主应用。首次使用可以从研究计划开始。

> 请用 $cosmos-pilot 比较两次巡天数据发布的观测量定义、样本重叠和协方差变化。在相同的宇宙学模型下设计一个可检验的物理对照，列出还缺少的材料，暂不运行计算。

实际研究时需要提供文献、数据、已有代码和计算资源范围。请检查将要执行的命令。宿主智能体提供模型和执行环境，无需另外启动科研平台。路由文档中提到的其他专业技能为可选工具。

## 方法迁移与修订

先复现必要的原始计算，确定物理判据并核对数据定义、单位和假设。初次迁移时同时引入计划内的改动，检验完整计算。检验未通过时，保存失败记录，从参照计算出发逐项排查。若第 n 步存在实现错误，保留此前已通过的改动，修正并复测第 n 步。通过后再进入下一步。全部改动完成后，重新检验完整计算。物理假设改变时，需要与研究者重新评估原判据的适用性。

## 可选的 Python 工具

[配套代码](csrp)用于记录计算依赖、核对输入和结果文件、保留修订记录。程序只检查通过接口登记的内容，不会自动读取智能体对话。以下命令复核十项软件行为，无需模型密钥、网络、GPU 或真实观测数据。

```bash
python -m unittest discover -s tests -p test_revision_evidence.py -v
```

测试使用临时文件，仅检验程序行为。技能包另有 15 个[提示场景](skills/cosmos-pilot/test-prompts.json)，供检查智能体理解研究规程的情况。复算特定物理研究还需要相应数据、模型和分析程序。本仓库不含私人研究记录、论文原稿或物理案例数据。

## 授权与引用

本仓库中的代码和技能材料采用 MIT 许可证。请按 [CITATION.cff](CITATION.cff) 引用实际使用的软件版本，并记录所用的宿主智能体、模型、研究配置和数据版本。
