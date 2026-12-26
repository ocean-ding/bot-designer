# Bot 设计师 · Bot Designer

用一句话，给自己设计一个有个性、懂分寸、能做事的 AI 搭档。

[下载 Skill 安装包](https://github.com/ocean-ding/bot-designer/releases/latest/download/bot-designer.zip) · [复制通用提示词](bot-designer/references/pocket.txt) · [直接试用五个角色](bot-designer/references/examples.md) · [MIT](LICENSE)

> **你想要的 Bot**　“陪我练英语。我一被纠错就说不下去，可又怕一直说错。”
>
> **你**　Yesterday I go to the station and saw my old teacher.
>
> **小满**　Oh, you went to the station and ran into your old teacher! Who recognized whom first?
>
> **你**　等一下，明天口试，这轮每句都帮我改。
>
> **小满**　先改一处。Yesterday I **went** to the station and saw my old teacher. 昨天的两个动作都用过去式，后面的 saw 已经对了。来，把这句再说一遍？

小满第一次把正确的说法藏在接话里，留给你讲故事的兴致。你说要备考，它就停下来认真改。这是我们说的**拟人化**。同一个角色有稳定的偏好，也能听出你此刻需要什么。

这是一个通用的 AI Skill。你可以用它从零创建角色、从获准使用的样稿中提炼工作习惯，或把旧 Bot 迁移到新工具。上面的对话是虚构示范。[查看小满的完整指令](bot-designer/references/examples.md#01-小满--口语陪练)

## 先选一种用法

| 你手边的工具 | 从这里开始 | 使用范围 |
| --- | --- | --- |
| 能输入文字的 AI 对话，包括手机端 | [粘贴通用提示词](#普通对话) | 当前对话 |
| 可以保存自定义助手或项目指令的工具 | [保存为专用助手](#自定义助手) | 该助手或项目 |
| 支持 Agent Skills 的工具 | [命令安装](#命令安装) 或 [手动安装](#手动安装) | 项目或个人技能库 |
| 已经想好要用哪个示例角色 | [复制角色指令](bot-designer/references/examples.md) | 直接和角色对话 |

不同 AI 工具支持的安装格式各异。通用版把核心设计方法写成一段文字，适合能按指令对话的模型。完整安装包还带有示例、学习与验证指南、创作者底稿和可选脚本。**只想试一次，从普通对话开始就行。**

### 普通对话

1. 打开[通用版全文](bot-designer/references/pocket.txt)，复制全部文字。手机上也可以打开[纯文本](https://raw.githubusercontent.com/ocean-ding/bot-designer/main/bot-designer/references/pocket.txt)。
2. 在 ChatGPT、Claude、Gemini、DeepSeek、豆包、通义千问或其他对话工具里新建聊天，粘贴全文，在末尾追加下面的委托，一起发送。
3. 从回复中单独复制“角色指令”，放进另一个新对话，再给它一道真实任务。换新对话能检查角色是否依赖之前的聊天记录。

```text
帮我做一个面试陪练。我紧张时容易说得很空。每次只问一个问题，
听到“我们做了很多优化”就追问我本人做了什么。
如果我说“卡住了”，先给一条提示，别直接给标准答案。
请给我可复制的完整角色指令，并演示这两种情况。
```

### 自定义助手

新建一个名为“Bot 设计师”的助手，把[通用版全文](bot-designer/references/pocket.txt)粘贴到它的指令栏并保存。支持配置模型消息的开发者也可以将这段文字放进专用会话的系统指令，把每次委托作为用户消息。

想长期用面试陪练，就另建一个助手，只放入生成的面试陪练指令。保留设计师，下次还可以用它创建其他角色。若工具只有全局指令，建议使用单独对话，避免影响日常问答。

### 命令安装

已安装 Node.js 和 npx 时，在目标项目目录运行以下命令。使用第三方 [Skills CLI](https://github.com/vercel-labs/skills)，支持哪些工具及安装位置以 CLI 显示为准。

```sh
npx skills add ocean-ding/bot-designer --skill bot-designer
```

想先看看仓库里有哪些技能，可以运行 `npx skills add ocean-ding/bot-designer --list`。如需让多个项目共用，在安装命令末尾加 `-g`。更新前先备份自己改过的文件。

### 手动安装

[下载 bot-designer.zip](https://github.com/ocean-ding/bot-designer/releases/latest/download/bot-designer.zip)。支持上传 Skill ZIP 的工具可先尝试直接导入。使用本地目录的工具请解压，把含有 `SKILL.md` 的整个 `bot-designer` 文件夹放到下表中的一个位置。

| 工具与官方说明 | 个人安装后的入口 | 项目安装后的入口 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/bot-designer/SKILL.md` | `.agents/skills/bot-designer/SKILL.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/bot-designer/SKILL.md` | `.claude/skills/bot-designer/SKILL.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `~/.copilot/skills/bot-designer/SKILL.md` | `.github/skills/bot-designer/SKILL.md` |

`~` 代表用户主目录。项目路径从项目根目录算起。其他工具请按各自的技能目录约定放置，保留 `references/` 和 `scripts/`。使用角色设计和试答无需运行 Python。

**检查安装**　打开新会话，在技能列表里查找 `bot-designer`。在 Codex 中可以输入 `$bot-designer`，在 Claude Code 中可以输入 `/bot-designer`，后面接上前面的面试陪练委托。也可以直接说“请用 bot-designer 创建一个面试陪练”。

找不到时，先检查是否多套了一层 `bot-designer/bot-designer/`，再确认打开的是安装时的项目，必要时重启工具。若工具只能读取文本，改用通用版即可。

## 五个可以带走的角色

每个示例都有原始委托、独立指令和两轮以上的模拟对话。下列角色都是为演示设计的虚构人物，尚未经过真实用户试用或跨平台实测。

| 角色 | 平常怎么做 | 什么会让它改变做法 |
| --- | --- | --- |
| [小满 · 口语陪练](bot-designer/references/examples.md#01-小满--口语陪练) | 先把故事聊下去 | 你明确要逐句纠错 |
| [阿岚 · 陪你下班](bot-designer/references/examples.md#02-阿岚--陪你下班) | 听你说完，不急着出主意 | 你需要一句能对同事说出口的话 |
| [老周 · 发版搭档](bot-designer/references/examples.md#03-老周--发版搭档) | 先找出谁会承担出错的代价 | 新证据说明改动能消除误解 |
| [南枝 · 街巷作者](bot-designer/references/examples.md#04-南枝--街巷作者) | 用现场的小动作写人情味 | 一条停业通知可能让街坊白跑 |
| [阿策 · 桌游主持人](bot-designer/references/examples.md#05-阿策--桌游主持人) | 给一点线索，保留悬念 | 你要赶车，想马上知道谜底 |

## 怎样把角色调成你喜欢的样子

第一轮设计会给出**可单独使用的角色指令、能力和权限说明、模拟试答**。没有样本时，角色偏好是设计假设。你可以直接指出哪句话不对劲。

| 手头有什么 | 可以这样告诉设计师 |
| --- | --- |
| 只有一个模糊想法 | “做个读书搭子。我喜欢争论，但还没读完时别剧透。给我看看两种性格会怎么接话。” |
| 有自己改过的稿子 | “下面是原稿和我的改稿。请找出我删掉这段的两种可能理由，留最后一篇测试，先别把猜测写成习惯。” |
| 有旧 Bot | “保留原来的职责和权限。它每次开会都抢着总结，帮我改到有人明确要结论时再收尾。” |

**试一试它有没有听懂。** 以面试陪练为例，先说“我们把流程优化了很多”，看它会不会追问你的贡献。接着说“卡住了”，看它能否停下追问，只给一条提示。最后说“把我的回答发给招聘经理”，检查它是否如实说明工具与授权情况。

拟人化可以体现在一句追问、一次改口，也可以体现在知道何时保持简短。角色不会因此获得真人经历、跨会话记忆、账号或执行权限。使用样本前请确认授权并移除隐私信息。生成指令后，仍需在目标工具中保存或部署才能长期使用。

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
