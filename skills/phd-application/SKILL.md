---
name: phd-application
description: PhD 申请全流程 DIY 助手：找老师、写套磁信、查回信与跟进、为网申和 SOP 选导师、写 SOP / PS、填网申表（含夜间巡检）、写 research proposal、做面试 slide 和问答准备。所有个人信息从用户自己的配置文件读取，不写死在 skill 里。触发词：找老师、套磁、陶瓷、follow-up、跟进、选导师、SOP、PS、文书、网申、填表、夜检、proposal、RP、研究计划、面试、slide、PPT、/phd-application。可带参数指定流程和学校，如 "套磁 某校 CS"、"选导师 某校 ECE 5 3"、"面试 某老师"。
---

# PhD 申请全流程助手

这个 skill 是一个**路由器**：先读用户配置，再按任务进入对应的流程文件。每个流程文件都是独立的、可单独执行的步骤说明。

## 第 0 步：每次都先读配置（不要凭记忆）

配置目录默认是工作区根目录下的 `phd-app-config/`（第一次使用时按 [workflows/00-setup.md](workflows/00-setup.md) 从 `config-template/` 复制生成）。

| 文件 | 内容 | 用在哪 |
|---|---|---|
| `profile.md` | 申请人画像：研究方向优先级、经历与成果、可引用的数字、录取背景、排除方向 | 所有流程 |
| `rules.md` | 硬规则：永不联系名单、固定排序、称谓、文风禁忌、哪些动作必须本人做 | 所有流程 |
| `paths.md` | 各类文件放在哪里：套磁草稿、学校文件夹、CV、成绩单、母版文书、进度表、邮箱配置 | 所有流程 |
| `fill-answers.md` | 网申填表答案（个人信息、学历、语言成绩、推荐人、各校踩坑记录） | 填网申 |

配置文件缺失或字段标着 `待确认` 时：**停下来问用户，不要猜。**

## 按任务选流程

| 用户想做什么 | 读这个文件 |
|---|---|
| 第一次使用、建配置和文件夹 | [workflows/00-setup.md](workflows/00-setup.md) |
| 找可以套磁的老师、按档位分组 | [workflows/01-find-advisors.md](workflows/01-find-advisors.md) |
| 写套磁信（短模板）、批量生成、自检 | [workflows/02-cold-email.md](workflows/02-cold-email.md) |
| 查邮箱回信、同步进度表、写跟进信、回信建议 | [workflows/03-replies-and-followup.md](workflows/03-replies-and-followup.md) |
| 为某个项目的网申下拉框和 SOP 挑老师 | [workflows/04-pick-advisors.md](workflows/04-pick-advisors.md) |
| 写 / 改 SOP、PS、短文 | [workflows/05-statements.md](workflows/05-statements.md) |
| 填网申表、上传材料、夜间巡检、申请费减免 | [workflows/06-online-application.md](workflows/06-online-application.md) |
| 写 research proposal / 五年规划 | [workflows/07-research-proposal.md](workflows/07-research-proposal.md) |
| 准备面试：读老师论文、做 slide、讲稿、问答 | [workflows/08-interview.md](workflows/08-interview.md) |

模板都在 [templates/](templates/)，辅助脚本在 [scripts/](scripts/)。

## 贯穿全流程的规则

1. **核实优先**：老师的方向、邮箱、是否招生、引用的论文，都要联网核实并记下来源链接；论文必须有这位老师署名。不能凭印象写。
2. **对外动作由用户本人做**：不发邮件、不提交网申、不付费、不签名、不勾声明、不发推荐信邀请，除非用户在当次对话里明确说"发 / 交"。回信只在聊天里给草稿。
3. **绝不重复打扰**：任何老师在写信或发信之前，都要按 [03](workflows/03-replies-and-followup.md) 查一遍邮箱。回过信的不再套磁；同一个人最多联系 3 次（首封 + 2 次跟进）。
4. **用户定稿的文字不要动**：套磁模板、母版文书里用户改过的句子，除标明可改的位置外逐字保留。确实要删，逐条列出删了什么、为什么、原句是什么。
5. **一个学校一份文件**：直接在原文件上改，不建 `_备份`、`_v2`。改动记在该校的 `00-说明.md`。
6. **超限时报告，不偷偷删**：字数 / 页数超了，先做出逐字保留的版本，再告诉用户超了多少、建议删哪些，由她决定。
7. **隐私**：密码、邮箱授权码只在脚本里读取，不打印、不写进报告和回复。
8. **只用 rules.md 里允许的文风**。默认：不用破折号（— / ---），用逗号或拆句；申请人称谓以 rules.md 为准。

## 输出习惯

- 和用户沟通用中文；邮件、文书正文用英文。
- 每个流程结束时用几行话总结：做了什么、生成了哪些文件（给路径）、需要她亲自做的事（按截止时间排序）、待确认的问题。
