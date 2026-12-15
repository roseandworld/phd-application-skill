# PhD 申请全流程 DIY Skill（Claude Code）

一个给 [Claude Code](https://claude.com/claude-code) 用的 skill，把 PhD 申请里最耗时的几件事做成可重复的流程：

**找老师 → 写套磁信 → 查回信和跟进 → 为网申和 SOP 选导师 → 写文书 → 填网申 → 写 research proposal → 做面试 slide**

这些流程来自一个申请季里真实踩过的坑，整理成了通用版本：skill 里**不含任何个人信息**，你的背景、规则、路径都写在自己本地的配置文件里。

## 安装

```bash
git clone https://github.com/roseandworld/phd-application-skill.git
# 复制到 Claude Code 的个人 skill 目录
cp -r phd-application-skill/skills/phd-application ~/.claude/skills/
```

Windows（PowerShell）：

```powershell
Copy-Item -Recurse phd-application-skill\skills\phd-application $HOME\.claude\skills\
```

然后在你放申请材料的文件夹里打开 Claude Code，说"帮我初始化申请配置"，它会按 [00-setup](skills/phd-application/workflows/00-setup.md) 和你一起填配置。

## 导航

| 阶段 | 你可以这样说 | 流程文件 | 用到的模板 / 脚本 |
|---|---|---|---|
| 0. 初始化 | "初始化申请配置" | [00-setup](skills/phd-application/workflows/00-setup.md) | [config-template/](skills/phd-application/config-template/) |
| 1. 找老师 | "帮我找 X 校 CS 可以套磁的老师" | [01-find-advisors](skills/phd-application/workflows/01-find-advisors.md) | [round-summary](skills/phd-application/templates/round-summary.md) |
| 2. 套磁 | "给这批老师写套磁信" | [02-cold-email](skills/phd-application/workflows/02-cold-email.md) | [cold-email-short](skills/phd-application/templates/cold-email-short.md)、[prof-draft](skills/phd-application/templates/prof-draft.md)、[template_diff.py](skills/phd-application/scripts/template_diff.py) |
| 3. 回信与跟进 | "查一下谁回信了"、"写跟进信" | [03-replies-and-followup](skills/phd-application/workflows/03-replies-and-followup.md) | [cold-email-followup](skills/phd-application/templates/cold-email-followup.md)、[check_replies.py](skills/phd-application/scripts/check_replies.py) |
| 4. 选导师 | "X 校 ECE 网申选 5 位、SOP 写 3 位" | [04-pick-advisors](skills/phd-application/workflows/04-pick-advisors.md) | [school-readme](skills/phd-application/templates/school-readme.md) |
| 5. 文书 | "写 X 校的 SOP" | [05-statements](skills/phd-application/workflows/05-statements.md) | [sop-skeleton.tex](skills/phd-application/templates/sop-skeleton.tex)、[essay-requirements](skills/phd-application/templates/essay-requirements.md)、[latex_check.py](skills/phd-application/scripts/latex_check.py) |
| 6. 网申 | "帮我填 X 校网申"、"夜检" | [06-online-application](skills/phd-application/workflows/06-online-application.md) | [fill-answers](skills/phd-application/config-template/fill-answers.md)、[nightly-report](skills/phd-application/templates/nightly-report.md) |
| 7. Proposal | "给 X 老师写一个 research proposal" | [07-research-proposal](skills/phd-application/workflows/07-research-proposal.md) | [proposal](skills/phd-application/templates/proposal.md) |
| 8. 面试 | "准备和 X 老师的面试 slide" | [08-interview](skills/phd-application/workflows/08-interview.md) | [interview-qa](skills/phd-application/templates/interview-qa.md)、[figure-prompts](skills/phd-application/templates/figure-prompts.md) |

主入口 [SKILL.md](skills/phd-application/SKILL.md) 负责读配置、按任务分派到上面的流程，并规定贯穿全流程的规则。

## 目录结构

```
skills/phd-application/
├── SKILL.md               # 入口：读配置 → 选流程 → 全局规则
├── workflows/             # 8 个流程，每个可单独执行
├── templates/             # 套磁信、跟进信、汇总表、学校说明、文书要求、夜检报告、proposal、面试问答、配图 prompt、SOP 骨架
├── config-template/       # 你要复制到本地填写的配置：profile / rules / paths / fill-answers
└── scripts/
    ├── check_replies.py   # IMAP 只读扫描回信（地址、线程、显示名、正文四种匹配）
    ├── template_diff.py   # 检查套磁信是否逐字保留了定稿模板
    └── latex_check.py     # 编译文书，报页数、词数、残留 \todo、破折号
```

## 设计原则

1. **个人信息只在本地配置里**，skill 本身可以公开分享。`.gitignore` 默认忽略 `phd-app-config/`。
2. **对外动作由你本人做**：Claude 不发邮件、不提交、不付费、不签名，除非你当次明确说"发"。
3. **所有关于老师的结论都要联网核实**并给出处，不凭模型记忆。
4. **不重复打扰老师**：发信前查遍邮箱所有文件夹；回过信的不再套磁；一个人最多联系 3 次。
5. **你定稿的文字不被改写**：模板逐字照抄，文书只改学校段，超限时报告而不是偷偷删。

## 依赖（按需）

- Claude Code
- Python 3.9+（脚本只用标准库）
- TeX 发行版（`pdflatex`），可选 `pdftotext`
- 填网申：浏览器自动化 MCP（例如 Playwright MCP）
- 做 PPT：任一能编辑 PowerPoint 的 MCP 或 skill

## 免责

skill 只是工作流程和模板。各校网申系统、截止时间、招生政策每年都会变，以学校官网为准。是否联系某位老师、提交什么内容，由你自己决定。

## License

MIT
