---
name: 插件冲突只改 embed-code-file，不动 code-styler
description: 处理 Obsidian 插件冲突时，只允许修改 embed-code-file 插件代码，禁止改动 code-styler 插件及其设置
type: feedback
---

修复 Obsidian 插件冲突（如 Code Styler 与 Embed Code File）时，只修改 `.obsidian/plugins/embed-code-file/` 下的文件，不要改动 `.obsidian/plugins/code-styler/`（包括其 `main.js` 与 `data.json` 设置）。

**Why:** 用户明确要求保留 code-styler 的原始行为与配置（主题、excludedLanguages、白名单等），只希望 embed-code-file 渲染出的代码块不受其影响。

**How to apply:** 遇到两插件交互问题时，优先在 embed-code-file 侧做「自我屏蔽/防御」（例如给自己渲染的 `pre` 加 Code Styler 选择器唯一排除的 `.frontmatter` 类，并在自家 styles.css 做可见性兜底）。同时提醒用户：插件升级会覆盖这些手改。