# AI 咨询管家 V1 部署说明（药品知识优先版，第一阶段）

对应审核库 #191。原型 V0.3.2 药品版 50 题已于 2026-12-28 通过 50/50（虚构问题，原型环境）。本文件说明正式版代码、默认状态和上线前必须完成的事项。

## 一、默认状态：关闭
合并这份代码后，网站**没有任何变化**：
- 只有内部测试页 `/concierge-test/` 加载聊天窗。该页设为 noindex，不进 sitemap。其他页面都不加载。
- 没有设置 `CONCIERGE_ENABLED=1` 时，接口不调用模型、不发邮件、不写台账，只返回官方微信和邮箱。

## 二、文件
| 文件 | 作用 |
|---|---|
| `api/_concierge-core.js` | 规则和提示词，与原型 V0.3.2 一致：本地硬规则、药名匹配、去掉资料外英文名、违规回答拦截 |
| `api/_concierge-drugs.json` | 359 款药的别名索引，由 `scripts/build_concierge_index.py` 生成，CI 检查是否过期 |
| `api/_concierge-faq.json` | 第二意见 40 问 |
| `api/concierge.js` | 回答接口。不保存对话；不自动重试；出错或额度用完时显示官方联系方式 |
| `api/concierge-log.js` | 每次咨询写一行来源台账；用户点“需要人工沟通”时发一封内部提醒邮件 |
| `assets/jmai-concierge.js` | 右下角聊天窗 |
| `concierge-test/index.html` | 内部测试页，可用真实接口跑 46 题 |
| `tests/concierge-core.test.cjs` | 离线测试（含 4 道来源台账题），CI 自动运行 |

## 三、第一阶段的隐私边界（比原计划更保守）
- **不收集病情、姓名、联系方式。**第二意见路径只回答流程问题。用户开始描述病情时，提示联系官方微信或邮箱。
- 提醒邮件和台账只有 7 个字段：日期、渠道、来源、药品页、咨询类型、状态、备注（空）。不含对话原文。
- 对话经 Anthropic API 处理。按 Anthropic 的 API 政策，数据默认不用于训练、标准保留最长 30 天。聊天窗顶部写明“本站不保存对话内容”，并提醒不要输入姓名、联系方式、病历。
- 原 V0.2 的同意说明、预评估和 30 天摘要保存留到第二阶段，另做隐私验收。

## 四、上线前必须完成（Founder 操作或批准）
1. **Claude API**：Founder 在 platform.claude.com 用自己的账号开通 API 计费。
   - 新建一个工作区，例如 `japanmedai-concierge`。
   - 预充值 10 美元，月度支出上限设为 10 美元，关闭自动充值。
   - 在这个工作区建一把密钥，直接填进 Vercel，不经过聊天、邮件或 GitHub。
2. **Vercel 环境变量**（Project → Settings → Environment Variables，只在 Production 和 Preview 里设）：
   - `ANTHROPIC_API_KEY`：上一步的密钥
   - `CONCIERGE_ENABLED`：先只在 Preview 设为 `1`，测试通过后再设到 Production
   - `CONCIERGE_MODEL`：可选，默认 `claude-sonnet-5-5`。换模型必须重跑测试页
3. **真实接口测试**：在 Preview 网址打开 `/concierge-test/`，跑 46 题，要求全部通过。
   - 结果贴到 #191。
   - 换模型、改规则以后都要重跑。
4. **提醒邮件（可选，第一阶段可以先不开）**：
   - 在 Resend 验证发件域名，例如 `japanmedai.com`，需要加 DNS 记录，由 Founder 操作。
   - 设置 `RESEND_API_KEY` 和 `CONCIERGE_MAIL_FROM`，例如 `concierge@japanmedai.com`。
   - 收件默认是 wenteng33333@gmail.com。
5. **来源台账自动写入（可选）**：
   - 建一个 GitHub fine-grained token，只授权 `japanmed-ai-review-hub` 一个仓库的 Contents 读写。
   - 设为 `LEDGER_GITHUB_TOKEN`。
   - 不设置时不写入，由 Claude 按 Founder 口述人工补录同一张表。
6. **隐私政策**：/privacy/ 增加一段 AI 咨询说明，写明服务商、不保存对话、不收集病情。措辞由 Founder 确认。
7. **扩大到正式页面**：测试页通过后，先只在药品页加载聊天窗。另开 PR，由 Founder 说“合并”。

## 五、费用控制
- 总额度靠 Claude Console 的月度上限。达到上限后接口报错，页面自动显示官方微信和邮箱。官方文档说明计量可能有少量偏差，不能保证一分不超。
- 网站这边另有几道控制：
  - 每次回答最多 400 tokens；
  - 用户输入截到 300 字；
  - 只带最近 6 句用户原话；
  - 系统提示开启缓存；
  - 同一 IP 每小时最多 40 次调用模型。这个限制只在单个实例内有效。
- 剂量、价格、购买、寄送、特殊管理药、急症都由本地规则直接回答，不调用模型，也不产生费用。

## 六、出行期间
Founder 2027 年 1 月底到 2 月底在国内。如果 1 月 20 日前没有完成第四节第 1–3 步并经批准，就等 3 月回来再上线。不在无人值守时上线。
