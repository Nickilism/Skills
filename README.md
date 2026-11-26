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
