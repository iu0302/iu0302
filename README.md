![iu0302 · Retrieval evaluation and developer tools](cover.svg)

 RAG 检索评测工具：换了检索策略后，哪些问题再也找不到原来的参考文档？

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

### 个人作品 · [KnowCheck](https://github.com/iu0302/knowcheck)

批量检查 PDF、Word、Markdown 和 TXT，找出重复正文、解析异常和疑似截断的文本块。选中的文件可加入本地 AI 知识库，使用 Spring AI 和 Ollama 生成向量，通过 Lucene 检索，回答时展示来源文件、原文和位置。

[跨文档对照](https://github.com/iu0302/knowcheck/blob/main/docs/review.png)　/　[本地问答](https://github.com/iu0302/knowcheck/blob/main/docs/knowledge.png)　/　[体检报告 ↗](https://iu0302.github.io/knowcheck/)　/　[下载应用](https://github.com/iu0302/knowcheck/releases/latest)　/　[测试记录](https://github.com/iu0302/knowcheck/actions)

在跨文档对照示例里，写着 **7 天**和 **15 天**的两段退货规定，向量相似度比两段同义表述还高。KnowCheck 先找出相关片段，再标出数字和适用人群差异，供人工核对或交给本地模型复核。

### 个人作品 · [rag-rank-diff](https://github.com/iu0302/rag-rank-diff)

用 [Java SDK](https://github.com/iu0302/rag-rank-diff/blob/main/java/README.zh-CN.md) 从 Spring AI 或 LangChain4j 导出文档排名，也可以从 Dify 或 RAGFlow 批量采集。离线报告能逐条展示同一篇文档的排名变化，也可以在 CI 中检查关键文档是否掉出前 K 名。

在 [SciFact 公开基准](https://github.com/iu0302/rag-rank-diff/blob/main/benchmarks/README.md)上，用 SQLite FTS5 对 **5,183 篇文档、300 条查询**实测三种 BM25 配置。加入词干提取后，平均 Recall@10 从 **79.89%** 升至 **82.45%**，仍有 **8 条查询**丢失原有命中。打开逐条报告搜索 `873`，可以看到召回率不变时发生的文档替换。

**[质量与耗时趋势 ↗](https://iu0302.github.io/rag-rank-diff/history.html)**　/　[逐条报告](https://iu0302.github.io/rag-rank-diff/scifact.html)　/　[中文指南](https://github.com/iu0302/rag-rank-diff/blob/main/README.zh-CN.md)　/　[下载版本](https://github.com/iu0302/rag-rank-diff/releases/latest)　/　[测试记录](https://github.com/iu0302/rag-rank-diff/actions/workflows/ci.yml)

### 公开开发记录

[![GitHub 贡献日历与公开统计](calendar.svg)](https://github.com/iu0302?tab=overview)

<!-- activity -->
- 2026-12-28　外部 PR · [langgenius/dify-docs #1358](https://github.com/langgenius/dify-docs/pull/1358) · 已关闭
- 2026-12-21　发布 · [knowcheck v0.3.0](https://github.com/iu0302/knowcheck/releases/tag/v0.3.0)
- 2026-12-21　[knowcheck 76dcd32](https://github.com/iu0302/knowcheck/commit/76dcd32c23da7d9e9778f25a8d1f5be37c8f65ad) · Review stored passages across documents with local AI and traceable e&#8230;
- 2026-12-20　[knowcheck af52f6d](https://github.com/iu0302/knowcheck/commit/af52f6dc6a8abf78ad8f88b4c7fddb3673fea6ff) · Require a grounded citation field and exercise conditional answers wi&#8230;
- 2026-12-20　[knowcheck eb871fc](https://github.com/iu0302/knowcheck/commit/eb871fc4fdeed8831c2142f5c0d70030063f86ed) · Add local RAG with Spring AI&#44; Ollama and a persistent Lucene vector i&#8230;
- 2026-12-19　发布 · [rag-rank-diff v0.5.0](https://github.com/iu0302/rag-rank-diff/releases/tag/v0.5.0)
- 2026-12-19　[rag-rank-diff 71db375](https://github.com/iu0302/rag-rank-diff/commit/71db3754d9ec3d57a2686023fa59bb35ca5e340d) · Track retrieval quality and latency across runs and publish a SciFact&#8230;
- 2026-12-17　外部 PR · [langgenius/dify-sandbox #305](https://github.com/langgenius/dify-sandbox/pull/305) · 待审
<!-- /activity -->

[外部 PR](https://github.com/pulls?q=is%3Apr+author%3Aiu0302+-user%3Aiu0302+is%3Apublic)　/　[主页更新记录](https://github.com/iu0302/iu0302/actions/workflows/profile.yml)
