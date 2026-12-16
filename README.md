![iu0302 · Retrieval evaluation and developer tools](cover.svg)

我在做 RAG 检索评测工具，关心一个具体问题：换了检索策略后，哪些问题再也找不到原来的参考文档？

<p>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/python/python-original.svg" alt="Python" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/javascript/javascript-original.svg" alt="JavaScript" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/html5/html5-original.svg" alt="HTML5" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/git/git-original.svg" alt="Git" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/githubactions/githubactions-original.svg" alt="GitHub Actions" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/markdown/markdown-original.svg" alt="Markdown" width="32" height="32" />
</p>

### 个人作品 · [rag-rank-diff](https://github.com/iu0302/rag-rank-diff)

用三个 JSONL 文件离线对比两版检索结果，生成交互式报告。示例里，平均 Recall@2 从 **0.33** 升到 **0.83**。展开 `backup` 就能看到重复命中如何把 `storage` 从第 1 名挤到第 3 名。这样的退化也可以在 CI 中自动拦截。

**[在线体验报告 ↗](https://iu0302.github.io/rag-rank-diff/)**　/　[中文指南](https://github.com/iu0302/rag-rank-diff/blob/main/README.zh-CN.md)　/　[下载版本](https://github.com/iu0302/rag-rank-diff/releases/latest)　/　[测试记录](https://github.com/iu0302/rag-rank-diff/actions/workflows/ci.yml)

### 公开开发记录

[![GitHub 贡献日历与公开统计](calendar.svg)](https://github.com/iu0302?tab=overview)

<!-- activity -->
- 2026-12-16　外部 PR · [langgenius/dify-docs #1358](https://github.com/langgenius/dify-docs/pull/1358) · 待审
- 2026-12-16　外部 PR · [langgenius/dify-sandbox #305](https://github.com/langgenius/dify-sandbox/pull/305) · 待审
- 2026-12-16　发布 · [rag-rank-diff v0.1.0](https://github.com/iu0302/rag-rank-diff/releases/tag/v0.1.0)
- 2026-12-16　[8df46f5](https://github.com/iu0302/rag-rank-diff/commit/8df46f5ecc2ec5f5d25c3ac0c156a1358fb6eab3) · Update checkout and setup-python to v7 for CI
- 2026-12-16　[ceb7cdc](https://github.com/iu0302/rag-rank-diff/commit/ceb7cdc7f98af5f83b96d3af0259755f7c106c27) · Write UTF-8 from the installed CLI on Windows and verify the example &#8230;
- 2026-12-16　[38ad55b](https://github.com/iu0302/rag-rank-diff/commit/38ad55b87ae60b5fa659387d77ff483445f7ed66) · Package the CLI and add bilingual guides and cross-platform CI
<!-- /activity -->

[外部 PR](https://github.com/pulls?q=is%3Apr+author%3Aiu0302+-user%3Aiu0302+is%3Apublic)　/　[主页更新记录](https://github.com/iu0302/iu0302/actions/workflows/profile.yml)
