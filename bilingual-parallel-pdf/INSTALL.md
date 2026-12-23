# bilingual-parallel-pdf 安装说明

## 这个技能做什么

把一篇网页文章或长文本做成**中英逐段对照的 A4 纵向 PDF**，按阅读顺序连续排页，供打印阅读。拼版交给用户自己的打印机驱动（勾「小册子／骑马钉」），所以 PDF 本身必须是正常单页排版，绝不预拼版。

**触发说法**（说出任意一句即自动加载）：
- 把这篇做成中英双语对照，我要打小册子
- 这篇翻成中英对照 PDF，字大一点好打印
- 生成给孩子看的中英对照打印稿
- 以及类如「双语翻译生成小册子」「中英双语对照打印稿」「把这篇翻成中英对照打印出来」的说法

## 安装位置

解压后顶层就是 `bilingual-parallel-pdf/` 目录，整目录放到目标机器的 Today 用户技能目录：

```
.today/skills/user/bilingual-parallel-pdf/
```

即最终路径为 `.today/skills/user/bilingual-parallel-pdf/SKILL.md`。用户级技能目录放进去即被识别，**无需额外注册、无需改配置**。目录名必须保持 `bilingual-parallel-pdf`，与 SKILL.md frontmatter 里的 `name` 一致。

## 运行时依赖

| 依赖 | 用途 | 缺失时的表现 |
| --- | --- | --- |
| `python3`（3.8+） | 跑 `scripts/finalize_pdf.py` | 补白／书签步骤无法执行 |
| `pdf` 技能（Today 内置） | `$TODAY_SKILL_DIR/pdf/scripts/html_to_pdf.py` 负责 Chromium 渲染 | 无法把 HTML 转成 PDF，需先确认 pdf 技能已装 |
| `pypdf` | 读写页数、书签、字体信息（`pip install pypdf`） | `finalize_pdf.py` 的核验字段缺失 |
| `fonttools` | pdf 技能渲染时的字体子集校验（`pip install fonttools`） | 渲染脚本报缺模块 |
| `poppler-utils` | `pdffonts`、`pdftoppm`、`pdftotext` 目视与字体核验 | 第 7 步目视与字体嵌入检查做不了 |
| `imagemagick`（可选） | `montage` 拼缩略图抽查 | 只能逐页看 |

字体：需要系统装有 `Noto Serif` 与 `Noto Serif CJK SC`（英文必须落在比例宽度的拉丁衬线体上，否则撇号会出现全角空隙）。

## 安装后自检

用 skill-creator 的校验脚本检查这份技能，期望输出 `Skill is valid!`：

```bash
python3 "$TODAY_SKILL_DIR/skill-creator/scripts/quick_validate.py" .today/skills/user/bilingual-parallel-pdf
```

需要 `pyyaml`（`pip install pyyaml`）。返回 `Skill is valid!` 即结构有效。

再确认引用文件齐全（这四份必须都在）：

```bash
cd .today/skills/user/bilingual-parallel-pdf
ls SKILL.md assets/template.html references/typography.md references/verification.md scripts/finalize_pdf.py
```

## 目录内容

```
bilingual-parallel-pdf/
├── SKILL.md                    硬规则、流程、字号表、字体与标点、书签规则
├── INSTALL.md                  本文件（仅供安装参考，不影响技能加载）
├── assets/template.html        可直接改写的双语 HTML 骨架（字体栈／字号已内置）
├── references/typography.md    排印细则：字号表、字体栈、标点规范化、特殊元素、图片压缩
├── references/verification.md  核验三步、目视重点、汇报模板、命名与版本规则
└── scripts/finalize_pdf.py     补白到 4 的倍数、写书签、输出核验 JSON
```

## 一分钟验证技能是否真的能用

在装有 pdf 技能的机器上，把 `assets/template.html` 原样渲染一次：

```bash
python3 "$TODAY_SKILL_DIR/pdf/scripts/html_to_pdf.py" assets/template.html -o /tmp/probe.pdf
python3 scripts/finalize_pdf.py /tmp/probe.pdf --multiple 4 --headings assets/template.html --report /tmp/report.json
cat /tmp/report.json
```

期望：`multiple_ok: true`、`fonts_not_embedded: []`、`type3_fonts: []`、`pad_pages_have_text: false`。
