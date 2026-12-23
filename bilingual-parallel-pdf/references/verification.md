# 交付前的核验与汇报

## 必跑的三步

```bash
# 1) 渲染（本机适配：Chromium 无头打印，替代 Today pdf 技能）
chromium --headless --disable-gpu --no-sandbox \
  --print-to-pdf=book.pdf --no-pdf-header-footer "file://$PWD/book.html"
# 2) 补白到 4 的倍数 + 写书签 + 核验
PYTHONPATH=<pylibs 目录> python3 scripts/finalize_pdf.py book.pdf --multiple 4 --headings book.html --report report.json
# 3) 逐页目视（长文先拼图再抽查放大）
pdftoppm -r 80 -png book.pdf page && montage page-*.png -tile 4x -geometry +4+4 sheet.png
```

`finalize_pdf.py` 的 JSON 必须满足：`multiple_ok: true`、`fonts_not_embedded: []`、`type3_fonts: []`、`pad_pages_have_text: false`、`warnings: []`。任一项不满足先修再交付。

书签说明：Chromium 的打印管线**不会**生成文档大纲，所以书名与各级小标题的书签由 `finalize_pdf.py --headings book.html` 按 h1/h2/h3 顺序写入；中文小标题用 `p.h-zh`，不会产生中英重复条目。核验时用 `pypdf` 读 `reader.outline` 确认层级与页码。

## 目视重点

- 英文撇号、引号是否紧贴字母，没有全角空隙；中文标点是否全角。
- 英文段与其译文是否同页或相邻页，没有被拆散。
- 图片有没有跨页割裂、图注是否双语；表格有没有被切断。
- 带文字图片的图注：抽查图注页（对话、条目、短句三类各至少一页）——转录与原图逐字对得上、长文字图无省略、译文完整且术语与正文统一、结构化分行无括号连排、浅底色块无探出竖线、图与图注开头不分离。
- 有视频二维码占位的：逐个抽查二维码页，二维码清晰、带白边、双语标题与 URL 完整可读；`pdftotext` 确认 URL 文本正确无误。
- 标题层级是否清楚；页码是否在页脚居中。

## 汇报模板（缺一项都算没交付）

- 内容页数 ＋ 补白页数 ＝ 总页数（说明是 4 的倍数，便于驱动打小册子）。
- 打印用量：几张 A4 纸双面（总页数 ÷ 4），是否适合骑马钉；页数过多时只建议分册（用户不适合胶装，不要提议胶装）。
- 文件大小。
- 字号取值（英文正文／中文正文／各级标题）。
- 图片压缩前后字节对比，逐张列出；ppi 偏低的说明是原图所限。
- 带文字图片：总图数／含文字数／已处理数；难以辨认而只译主要标注的，逐处说明。
- 原文有嵌入视频／音频的：逐处列出二维码占位位置、视频标题与直链；未取得直链而指向原文页面的，如实说明。
- 字体是否全部嵌入（列实际字体名与数量）。
- 有无格式丢失；有哪些取舍（例如原网页商用字体换成本机 Noto Serif）。
- 若之前做过同一篇文章，明确说明这是新文件、旧版本未改动。

## 文件命名与版本

- `《题目》_中英双语对照.pdf`；改字号或版面时视为同一交付物的修改，另存新名（如 `_大字版`）并说明旧文件仍在。
- 不覆盖、不删除用户已有版本。
