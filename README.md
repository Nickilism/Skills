# Skills

个人自制的实用 Skills / 插件合集，涵盖各类 AI Agent 平台与效率工具，分享给有需要的人。

## Skills 列表

| Skill | 说明 | 类型 | 依赖 |
|-------|------|------|------|
| [weread-anki](./weread-anki/) | 微信读书划线 → Anki 闪卡 | 数据转换 | `weread` skill（API 模式需 `WEREAD_API_KEY`） |
| [notion-random-article](./notion-random-article/) | 从 Notion 文章收藏库随机推荐一篇值得重读的文章 | 推荐系统 | `NOTION_TOKEN` 环境变量 |
| [book-deep-read](./book-deep-read/) | 书籍深度阅读辅助工具 | 学习工具 | — |
| [movie-deep-read](./movie-deep-read/) | 电影深度解读报告（剧作主题 + 幕后制作），附一对一问答 | 学习工具 | — |
| [kid-English-passage](./kid-English-passage/) | 儿童英文段落生成与学习 | 教育工具 | — |
| [math-lament](./math-lament/) | 数学问题解答与讲解 | 教育工具 | — |
| [lexile-test](./lexile-test/) | 生成分级阅读理解选择题测验，检测孩子对英文书籍的理解程度并给出蓝思值参考 | 教育工具 | — |
| [netease-playlist-export](./netease-playlist-export/) | 网易云音乐歌单 →「歌名 — 歌手」文本导出，无需登录（仅公开歌单） | 数据转换 | Python `requests` |
| [photo-to-anki](./photo-to-anki/) | 书页照片/文字 → Anki 闪卡（问答卡 + 下划线挖空卡，pipe 分隔 CSV） | 学习工具 | — |
| [quicker-action-authoring](./quicker-action-authoring/) | 把需求或 iOS 快捷指令转成可导入的 Quicker 组合动作（V1 JSON） | 自动化 | Python 3 |
| [shortcuts-builder](./shortcuts-builder/) | 用自然语言生成、校验并签名 Apple 快捷指令（改编自 viticci/shortcuts-playground-plugin，MIT） | 自动化 | Python 3 |
| [notion-article-saving](./notion-article-saving/) | 把网页文章存入 Notion 文章收藏：中文梗概、全文明细、favicon 图标、双标签，存后回读验证 | 知识管理 | Notion 连接器 |
| [zettelkasten-weaving](./zettelkasten-weaving/) | 文章收藏 × 概念卡织网：旧文温习、建联系、经确认后带双向链接写回概念卡 | 知识管理 | Notion 连接器 |
| [anki-cards-from-text](./anki-cards-from-text/) | 文章段落/名句 → 简体中文 Anki 卡片 CSV | 学习工具 | — |
| [rss-for-no-feed-sites](./rss-for-no-feed-sites/) | 无原生 RSS 的站点自建 RSS（私有仓库 + GitHub Actions + secret gist） | 自动化 | GitHub |
| [deliverable-file-qa](./deliverable-file-qa/) | 交付文件包/脚本/安装包前逐项验证：链接、解压、启动、安装可见 | 质量保证 | — |
| [frontend-fix-local-verification](./frontend-fix-local-verification/) | 前端修复先本地复现验证，覆盖每页/共享组件/筛选状态/部署触发 | 质量保证 | — |
| [check-skill-exists-first](./check-skill-exists-first/) | 说「没有现成技能」前先查全所有来源并点名 | 流程 | — |
| [verify-service-live-before-recommending](./verify-service-live-before-recommending/) | 推荐第三方服务前先查其官方文档/状态确认仍在运营 | 流程 | — |
| [visual-identification](./visual-identification/) | 识别图片中是什么：候选渲染同图对比，不凭一眼断言 | 流程 | — |
| [proxy-rewrite-debugging](./proxy-rewrite-debugging/) | iOS 代理响应改写调试：冷启动检查、缓存状态、证书固定排查 | 调试 | — |
| [bilingual-parallel-pdf](./bilingual-parallel-pdf/) | 中英逐段对照 A4 PDF 小册子（流程源自 Today，本地适配：Chromium 渲染、字体与图注规则） | 学习工具 | Chromium、pypdf、segno |

## 项目特色

- 🚀 开箱即用的实用工具集
- 🔌 支持多个 AI Agent 平台
- 📚 涵盖学习、生产力、数据转换等多个场景
- 🛠️ 模块化设计，易于扩展和定制

## 使用说明

1. 根据需要选择对应的 Skill 目录
2. 查看对应目录下的文档了解使用方法
3. 配置必要的环境变量和依赖
4. 在你的 AI Agent 平台中集成或运行

## 许可

MIT
