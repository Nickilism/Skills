# 排印细则（CSS 与字体）

`assets/template.html` 已内置下列规则；改版式时按这里调整，不要另起一套。

## 字号与间距（A4 单页，字号按「缩成小册子后仍可读」定）

| 元素 | 英文 | 中文 | 行距 | 备注 |
| --- | --- | --- | --- | --- |
| 正文 | 14pt | 13.5pt | 1.5 / 1.7 | 驱动 2 合 1 约缩到 71%，缩后≈9.9pt / 9.6pt |
| 段间距 | 4mm | 4mm | — | 英中之间 2mm |
| 书名 | 25pt | 25pt | 1.3 | 居中 |
| 副标题 | 14pt | 13.5pt | 1.45 | 斜体、灰色 |
| 一级小标题（h2） | 17pt | 16pt | 1.35 / 1.5 | 中文用 `p.h-zh` |
| 二、三级小标题（h3） | 14.5pt | 14pt | 1.4 | |
| 图注 | 11pt | 10.5pt | 1.45 | |
| 脚注／参考文献 | 11pt | 11pt | 1.45 | |
| 表格 | 11pt | 11pt | 1.4 | 单元格内中文换行同级 |

调整理由：上一版 12.5／12pt 按 A4 缩印成小册子后仍偏小（用户实际打印阅读反馈），故默认字号整体上调一档；页边距同步由 20mm 收到 18mm 给正文让出宽度。缩比仍按驱动 2 合 1 约 71% 估算，缩后正文约 9.9／9.6pt。

页面：A4 纵向，页边距四边 18mm；页码放在 `@bottom-center`，字体写 ASCII 的 `"Noto Serif"`。

用户明确说不打小册子、只按 A4 阅读时，正文可降到英文 12pt／中文 11.5pt，并在交付说明里点明。

## 字体栈（关键）

```css
:root { --stack: "Noto Serif", "Noto Serif CJK SC", serif; }
```

- 拉丁在前、CJK 在后：ASCII 字母与标点命中 Noto Serif（比例宽度），汉字命中 Noto Serif CJK SC。
- **每个元素都要显式带字体栈**：`body`、`h1-h4`、`p`、`li`、`td`、`th`、`figcaption`、`blockquote`、`code`、`pre`、`a`，以及 `li::marker`。漏一处，Chromium 回退到系统字体，PDF 里就会出现 Type 3 字体（pdf 技能脚本会直接报错）。
- `@page` 的 margin box（页码、页眉）无法使用注入字体，只能写 ASCII 并指定 `"Noto Serif"`；中文页眉写进正文。
- 代码块与公式用 `"Noto Serif CJK SC", "Noto Serif", monospace`（CJK 等宽回退到 CJK 家族，避免 Type 3）。

## 标点规范化

- 撇号统一 `U+2019 ’`；引号 `U+2018 ‘`、`U+201C “`、`U+201D ”`。正文里不留直引号 `' "`。
- 只转换英文文本；中文段落标点保持全角（，。；：！？「」《》），不做 ASCII 替换。
- 弯撇号也必须由拉丁字体排：CJK 字体里的 `U+2019` 可能带全角前进宽度，看起来就是用户说的「撇号间隔特别大」。若改完字体栈仍有空隙，先查是否混入了全角符号 `U+FF07 ′`、`U+FF02 ＂` 或撇号两侧多余空格，再查该字符落在哪款字体上（`pdffonts` + 逐字 `pdftotext -bbox`）。
- 破折号用 `—`（U+2014）不加前后空格；省略号用 `…`（U+2026）。

## 分页控制

```css
.pair { break-inside: avoid; page-break-inside: avoid; margin-bottom: 4mm; }
.pair.long { break-inside: auto; page-break-inside: auto; }
h1, h2, h3, p.h-zh { break-after: avoid; }
figure, table, pre, blockquote { break-inside: avoid; }
```

英文段与其译文装在同一个 `.pair` 里，天然同页；单段特别长时加 `long` 类允许断开，避免整页留白。

## 图片

- 保留全部图片与原文位置；`figure` + `figcaption`，图注英文、中文各一行（`.cap-en` / `.cap-zh`）。
- 压缩配方（Pillow）：长边 1100–1400 px（≈150–200 DPI）、`quality=80`、`optimize=True`、转 RGB；含文字或图表细节的图 `quality=90`、长边可到 1400 px。
- 原图宽度 <300 px 的不要放大，按原样用，并在交付说明里写清 ppi 是原图所限。
- 记录每张图压缩前后字节数，用于交付汇报。

## 图中文字图注（识别、转录、翻译与结构化排版）

图片本身含英文文字时，译文必须进 PDF（硬规则 8），不能只放原图让读者自己看。完整流程：

### 识别：逐张分类

全部图片逐张视觉检查（不要只看文件名或 alt 文本），分三类：

- **含文字，必须译**：推文／短信截图、图表（坐标轴、数据标签、来源）、梗图文字、引言卡、对比图、流程图、光谱／象限标注、书封、标语、海报等，文字是内容的一部分。
- **不译**：纯照片、肖像、插图；附带标志（球衣号码、卡车／衣服上的 logo 等 incidental 文字）；空白分隔图。
- 拿不准的按含文字处理。记下总图数／含文字数／已处理数，汇报要用（HighAgency 实战：67 张中 40 张含文字）。

### 转录：逐字核对，不省略

- 图中英文逐字转录：OCR 或视觉读取后逐字校对，数字、专名、标点照原图；原文笔误照录，译文按正确意思处理。
- 长文字图（短信对话、推文、对比图、流程图）完整转录，不省略、不概括、不只译大意。
- 字迹潦草难以逐字辨认的（如手绘草稿、战略图小字）：译可辨认的主要标注，图注 `.it-note` 说明难以逐字辨认，不猜测编造。

### 翻译：双语都在图注里

- 图注同时给英文原文与中文译文（与正文逐段对照一致），不只给译文。
- 术语译名与正文统一（同一概念全文一个译名，如 high agency＝高能动性）；习语／俚语／文化背景词加简短注释；语言适合孩子读。
- 图注放在图片下方，不遮挡、不改原图（不做图上叠字）。

### 排版：结构化分行，禁止括号连排

图片本身含文字（短信／推文截图、梗图、图表、流程图、对比图等）时，图注要转录图中英文并翻译。**禁止把转录与译文写成一整段「英文（中文）英文（中文）……」括号连排**——2026-12-16 用户截图反馈 HighAgency 依恋陷阱短信图注整段连排、阅读非常不方便，40 处图注全部返工。按内容类型分行：

- **对话／短信类**：按对话轮次分行，每轮一个块；标说话方（短信截图用「蓝方／灰方」，或按人物名）；每轮英文原文一行、中文翻译一行，不用括号夹译文。同一方连续多条气泡可逐条分轮。
- **列表／条目类**（对比图、流程图、光谱／象限标注、图表数据）：逐条分行，每条英一行中一行；有左右／分组结构的先加分组标题行（如「左：Last Principles Thinker（末性原理思考者）」），流程图保留箭头顺序。
- **短句类**（梗图一两句、书封、标语）：可紧凑，但英文与中文仍分行，不写「英文（中文）」同行括号。
- 纯说明性文字（图中位置、人物在哪一格等）单独成 `.it-note` 行，不与转录混排。

HTML 结构（`.imgtext` 块，浅底色块与正文区分；字号沿用图注 11／10.5pt）。**不要用左边框**：2026-12-16 用户反馈图注左上角有一截难看的竖线——根因是 `.imgtext` 当时是 inline 的 `<span>` 又带 `border-left` 与上下 padding，行内盒的边框会探出首行上方；改浅底色块且必须 `display: block`：

```html
<figcaption><span class="imgtext">
  <span class="it-head">图中文字（短信对话，联系人 Attachment Trap 依恋陷阱）</span>
  <span class="it-turn"><span class="it-who">蓝方</span><span class="it-en">Hey - any updates on breaking me out of this jail?</span><span class="it-zh">嘿——把我弄出这监狱的事有进展吗？</span></span>
  <span class="it-turn"><span class="it-who">灰方</span><span class="it-en">I’d love to help but I’ve got other commitments</span><span class="it-zh">我很想帮忙，但我有别的安排。</span></span>
</span></figcaption>
```

```css
.imgtext { display: block; background: #f6f4ef; border-radius: 1.2mm; padding: 2.6mm 3.5mm 2.8mm; margin-top: 2.2mm; text-align: left; }
.imgtext .it-head { display: block; font-weight: 700; color: #333; font-size: 10.5pt; margin-bottom: 1.1mm; }
.imgtext .it-group { display: block; font-weight: 700; color: #333; font-size: 10.5pt; margin: 1.6mm 0 0.9mm; }
.imgtext .it-turn, .imgtext .it-item { display: block; margin: 0 0 1.1mm; break-inside: avoid; }
.imgtext .it-who { display: inline; font-weight: 700; color: #333; font-size: 9.5pt; margin-right: 2mm; }
.imgtext .it-en { display: inline; font-size: 11pt; line-height: 1.4; color: #222; }
.imgtext .it-item .it-en { display: block; }
.imgtext .it-zh { display: block; font-size: 10.5pt; line-height: 1.5; color: var(--muted); }
.imgtext .it-note { display: block; font-size: 10.5pt; line-height: 1.5; color: var(--muted); margin-top: 1.2mm; }
figure { break-inside: auto; }
figure img { break-after: avoid; }
```

分页：图注变高后 `figure { break-inside: avoid }` 会造成大片留白（HighAgency 实测多出约 5 页）；改图注块内每轮／每条 `break-inside: avoid`、图片 `break-after: avoid`（图不与图注开头分离），允许长图注跨页但不在一轮中间断开。页数因此增加属正常，汇报时说明。

## 视频与嵌入媒体（二维码占位）

- 原文嵌入的视频／音频在 PDF 里无法播放，在原位做二维码占位框：二维码 38mm 见方、带白边（本地生成，如 segno），下方双语标题（英文一行、中文一行，与图注字号一致）＋完整 URL 文本。不直接删除、不只留说明段。
- 直链回原站核实：看页面源码的 iframe／embed 嵌入源，或用真实浏览器打开原站对应位置确认；核对视频内容与上下文对应（标题、作者在其他访谈中的说明等）。找不到确切直链不编造，二维码指向原文页面，框内双语注明「未能取得直链，扫码打开原文滚动到这一部分观看」。
- 防误判：文本抓取中缺失的图片编号不等于视频——分隔线、装饰图也会提取丢失。判定为视频前必须浏览器核查原站对应位置；确认是分隔线／装饰的，恢复为分隔线（`<hr>` 或等效样式），不加二维码。
- 占位框整体 `break-inside: avoid`，不要被分页割裂。

## 特殊元素

- **表格**：表头与每个单元格都双语——英文一行，中文用 `<span class="zh">` 换行缩一号；表格整体 `break-inside: avoid`。
- **代码块**：代码本身不翻译，仅在代码块前给一句双语说明；`pre` 用 `white-space: pre-wrap`、等宽 CJK 回退。
- **公式**：公式保持原样，只翻译公式周围的文字与符号说明；行内公式用 `<span class="math">`，不要转成图片。
- **列表**：`ul/ol` 内每个 `<li>` 英文一行、中文一行，或英文列表后紧跟一份中文列表，二选一全文统一；标记的字体必须显式指定。
- **引用块**：`blockquote` 内英文段与中文段成对，左侧竖线保留。
- 原文的颜色、段落缩进、对齐方式、分栏在能保留时保留；字体与字号按本技能统一取值，不追求逐像素复刻网页排版。

## 版面初检标准（2026-12-21 用户提供）

排版完成后按这组数值初检，不达标先调版心/字号再交付：

- 单栏、左对齐（不两端对齐、不居中正文）。
- 一般读者正文至少 12pt；行距至少为字号的 1.2 倍。来源：新西兰政府印刷易读指南 https://govtnz.github.io/web-a11y-guidance/ka/accessible-ux-best-practices/designing-documents-for-print
- 中文横排每行通常约 17–40 个汉字，最长不宜超过 48 字。来源：W3C 中文排版指南 https://www.w3.org/TR/clreq/?lang=en

## 不同内容类型的适配（2026-12-21）

现行模板按「散文逐段对照」调的。碰到下面类型，先判断再套模板，不要硬套：

- **诗歌/歌词**：保留原断行，不逐段合并；英中逐行对照，行距可收紧到 1.3；每行汉字数标准不适用（短行是体裁要求）。
- **对话/访谈/剧本**：按轮次分块，发言人标示双语；长独白仍逐段对照。图注里的对话按硬规则 7。
- **学术/技术文（公式、代码、表格密集）**：公式代码不译（见特殊元素）；表格宽时允许横向跨页或缩小一号，但正文不跟着缩；脚注多时改文末注，避免页脚挤爆版心。
- **儿童读物**：字号上调一档（缩印后中文 ≥11pt），行距 1.8，段距加大；图片占比高时图注从简。
- **长文（>60 页缩印后）**：骑马钉太厚，汇报时建议分册（用户条件不适合胶装，2026-12-21 明说，不要再提议胶装）；目录/书签必备。
- **原文已是双栏/杂志版式**：不复刻分栏，仍单栏逐段对照（初检标准优先于原版式）。
- **判断原则**：初检标准（单栏左对齐、行距 ≥1.2、中文每行 17–40 字）是默认线；体裁要求冲突时体裁优先，但要在汇报里说明哪项让了、为什么。
