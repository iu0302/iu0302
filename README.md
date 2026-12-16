![iu0302 · Retrieval evaluation and developer tools](cover.svg)

我在做 RAG 检索评测工具，关心一个具体问题：换了检索策略后，哪些问题再也找不到原来的参考文档？

<p>
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/java/java-original.svg" alt="Java" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/spring/spring-original.svg" alt="Spring" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/python/python-original.svg" alt="Python" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/javascript/javascript-original.svg" alt="JavaScript" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/html5/html5-original.svg" alt="HTML5" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/git/git-original.svg" alt="Git" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/githubactions/githubactions-original.svg" alt="GitHub Actions" width="32" height="32" /> &nbsp;
  <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.17.0/icons/markdown/markdown-original.svg" alt="Markdown" width="32" height="32" />
</p>

### 个人作品 · [rag-rank-diff](https://github.com/iu0302/rag-rank-diff)

用 [Java SDK](https://github.com/iu0302/rag-rank-diff/blob/main/java/README.zh-CN.md) 从 Spring AI 或 LangChain4j 导出文档排名，也可以从 Dify 或 RAGFlow 批量采集。离线报告能逐条展示同一篇文档的排名变化，也可以在 CI 中检查关键文档是否掉出前 K 名。

在模拟示例里，平均 Recall@2 从 **0.33** 升到 **0.83**。展开 `backup` 就能看到重复命中如何把 `storage` 从第 1 名挤到第 3 名。

**[在线体验报告 ↗](https://iu0302.github.io/rag-rank-diff/)**　/　[中文指南](https://github.com/iu0302/rag-rank-diff/blob/main/README.zh-CN.md)　/　[下载版本](https://github.com/iu0302/rag-rank-diff/releases/latest)　/　[测试记录](https://github.com/iu0302/rag-rank-diff/actions/workflows/ci.yml)

### 公开开发记录

[![GitHub 贡献日历与公开统计](calendar.svg)](https://github.com/iu0302?tab=overview)

<!-- activity -->
- 2026-12-16　发布 · [rag-rank-diff v0.4.0](https://github.com/iu0302/rag-rank-diff/releases/tag/v0.4.0)
- 2026-12-16　[5dfad7d](https://github.com/iu0302/rag-rank-diff/commit/5dfad7de282233b5a918fca57aed695b24954ffb) · Export retrieval rankings from Spring AI and LangChain4j with opt-in &#8230;
- 2026-12-16　[f530b43](https://github.com/iu0302/rag-rank-diff/commit/f530b432d3154f9d75a59c2f9808d245167f12e5) · Collect Dify and RAGFlow rankings and replay saved responses offline
- 2026-12-16　[83a0573](https://github.com/iu0302/rag-rank-diff/commit/83a057382dcb0733538055b31026ec0e492f3a05) · Deploy the example from main to respect Pages branch protection
- 2026-12-16　外部 PR · [langgenius/dify-docs #1358](https://github.com/langgenius/dify-docs/pull/1358) · 待审
- 2026-12-16　外部 PR · [langgenius/dify-sandbox #305](https://github.com/langgenius/dify-sandbox/pull/305) · 待审
<!-- /activity -->

[外部 PR](https://github.com/pulls?q=is%3Apr+author%3Aiu0302+-user%3Aiu0302+is%3Apublic)　/　[主页更新记录](https://github.com/iu0302/iu0302/actions/workflows/profile.yml)
