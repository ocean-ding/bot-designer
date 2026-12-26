# Bot 设计师

从一句委托、几份获准使用的样本或一份旧设定出发，设计能独立使用的 Bot。交付角色指令、能力与权限说明，以及一组能看出取舍的试答。

**当前基线为 v2。** 通用 Skill、创作者底稿和打包工具在这个仓库维护。项目目录、宿主安装目录和已部署的 Bot 彼此独立。改源码不会改变正在使用的角色。

## 快速开始

[下载最新版 ZIP](https://github.com/ocean-ding/bot-designer/releases/latest/download/bot-designer.zip) · [直接查看手机通用版](bot-designer/references/pocket.txt) · [MIT 许可证](LICENSE)

解压 ZIP，把包含 `SKILL.md` 的整个 `bot-designer` 文件夹复制到宿主的个人技能目录。使用 Codex 时，目标路径为 `~/.codex/skills/bot-designer/SKILL.md`。更新前请备份已有版本。

已安装时，在支持 Skill 的新对话里输入下面的委托。

> 用 $bot-designer 创建一个培训助手。面对第一次使用产品的同事先做示范，面对熟练同事先找容易忽略的例外。用同一件事分别试答。

使用普通对话或手机时，复制[手机通用版](bot-designer/references/pocket.txt)，再描述需求。使用生成好的角色时，单独保存并粘贴其角色指令即可。

## 维护入口

| 想改什么 | 文件 |
|---|---|
| 设计过程和交付形式 | [SKILL.md](bot-designer/SKILL.md) |
| 样本、改稿和验证方法 | [学习与验证](bot-designer/references/learning.md) |
| 自媒体创作者的底稿 | [创作者模板](bot-designer/references/creator.md) |
| Orca 中的创建与迁移 | [Orca 接入](bot-designer/references/orca.md) |
| 从已隔离的 WeWrite 汇总中选择候选 | [范围筛选](bot-designer/scripts/shortlist.py) |
| 显示名称和默认提示 | [界面配置](bot-designer/agents/openai.yaml) |

## 测试与发版

在仓库根目录使用 Python 3 标准库即可。单元测试会在临时目录中检查打包内容和范围筛选。

```sh
python3 -m unittest discover -s tests -v
python3 build.py dist/next
```

第二行的输出位置可以换成外置盘上的新目录。已有目录不会被覆盖。构建产物包括可直接复制的 bot-designer 目录、同内容 ZIP、手机文本和创作者底稿。安装时只复制产物中的 bot-designer 目录到宿主的个人技能目录，更新前先检查并备份现有版本。

[女娲](https://github.com/alchaincyf/nuwa-skill)提供了留题和验证的思路，[WeWrite](https://github.com/imraywang/wewrite)提供了改稿分析的参考。两者均为可选参考。项目无需联网、其他业务仓库、账号凭据或运行中的 Orca 即可打包和测试。
