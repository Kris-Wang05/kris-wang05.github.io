# kris.zip 项目 Wiki & 交接说明（For Codex）

> 本文档用于完整同步 **kris.zip** 个人博客与数字档案馆的设计理念、审美边界、技术架构、现有文件清单与后续待办，方便 Codex 接手后直接推进 GitHub 建仓、域名部署与 `Collection` 扩展，同时不破坏已定稿的视觉气质。

---

## 1. 项目定位与目标

- **站点名称**：`kris.zip`
- **核心 Slogan**：`tech, nature and art`
- **建设目的**：
  1. 在信息流与算法推荐之外，建立一块安静、克制、长期可修订的**个人思考母本**（先在这里把技术、自然与艺术的长文写透归档，未来需要公开发声时再拆解到 X / 小红书等平台）。
  2. 维护一座**前 AI 时代人类手工美学档案馆（`Collection`）**，长期收藏纯粹由人类打磨的艺术、网站、电影、书籍与游戏。

---

## 2. 主理人审美、设计理念与不可触碰的红线

### 2.1 色彩与模式
- **默认模式：暖炭黑暗色（Default Dark）**
  - 背景：`#141413` | 卡片表面：`#1D1C19` | 暖沙色块：`#272520`
  - 主文字：`#F4F1EA` | 正文：`#DED9CE` | 辅文：`#9C968B`
  - 点缀色：暖陶土 `#D97757`、苔绿 `#7F9383`
- **可选模式：低反光暖燕麦纸浅色（Toggleable Light）**
  - 背景：`#F2EDE4`（特意压暗一档避免刺眼，**不要**改回纯白 `#FFFFFF` 或偏亮的 `#FAF9F5`）
  - 卡片表面：`#E8E1D5` | 暖沙色块：`#DDD4C4` | 墨色主字：`#141413`
  - 点缀色：陶土 `#C96442`、苔绿 `#5C7060`
- **风格参考**：Anthropic 暖纸色块层次 × Apple 画廊级留白 × Lilian Weng（Lil'Log）极简长文克制感。少边框、靠色块区分层次。

### 2.2 字体与文案克制
- **Slogan**：单行流动英文手写体（`Snell Roundhand` / `Savoye LET` / `Apple Chancery`），强制不换行（`white-space: nowrap`）。
- **中文正文与标题**：雅致宋体/衬线体（`Songti SC` / `STSong` / `Noto Serif SC`），正文约 `18.5px–19px`，宽松行距。
- **导航与胶囊按钮**：轻盈无衬线（`Avenir Next` / `Optima` / `SF Pro Text`）。
- **品牌字标与日期**：干净等宽体（`SF Mono` / `ui-monospace`）。
- **极简文案红线**：不显示阅读时长、字数统计、冗余小标题或自我解释的 Hero 介绍段——每个字都必须有存在价值。

### 2.3 已定稿的“无 Logo”与有机拼贴细节
- **无图形 Logo（已定稿，请勿恢复）**：
  - 此前尝试过孤树、水獭、Logobook 几何/3D 图标，最终确认**全站不需要图形 Logo**。
  - 顶栏中央仅留纯文字 `kris.zip`（`hugo.yaml` 已移除 `label.icon`）。
  - 首页 Hero 为**居中纯排版展签**，用背景对角线的淡色几何（左下暖沙圆角方 + 苔绿细弧线 + 右上淡陶土圆）取得视觉平衡。
  - 仅在浏览器标签页保留极简斜体 `k.` 印记（`static/favicon.svg`）。
- **保留的 5 处有机手绘拼贴微细节**：
  1. 全局极浅手作纸点纹底背景；
  2. Hero 背景的暖沙圆角方、苔绿弧线与陶土小圆；
  3. 首页文章列表右侧箭头（默认圆角方、悬停变圆并探出陶土小圆点）；
  4. `About` 页右侧的纯代码可交互手绘植物与剪纸拼贴 SVG（`about-collage-stage`，含悬停分层视差）；
  5. 文章末尾的三瓣花 + 淡陶土圆点尾标（`article-colophon`）。

### 2.4 `Collection` 页面的硬性要求
- 主题：**前 AI 时代人类手工美学**，支持 `All / Art / Web / Film / Books / Games` 分类筛选。
- **每条必须有可访问的权威外链**（禁止添加无链接条目）。
- **卡片标题旁严禁出现 `↗` 箭头**（标题本身直接可点击跳转）。
- **每张卡片均带封面图**（目前 12 张均已配齐本地封面；后续可按需替换为高质量压缩剧照/海报或继续沿用本地矢量风格）。

---

## 3. 技术方案与架构

- **静态站点生成器**：Hugo Extended（**要求 `>= v0.158.0`**，以兼容当前最新 `themes/PaperMod`）。
- **主题与定制方式**：PaperMod 作为基础框架（git submodule），所有视觉定制集中在 `assets/css/extended/custom.css`、`layouts/` 局部覆盖和 `data/collection.yaml`，不直接魔改 `themes/PaperMod` 内部源码。
- **功能特性**：KaTeX 数学公式（passthrough）、Fuse.js 本地搜索、RSS、原生 `@view-transition` 与平滑渐隐过渡。
- **推荐部署架构**：GitHub 仓库 + **Cloudflare Pages**（免费、全球及国内访问流畅、自动 HTTPS 与自定义域名绑定）；同时项目里也预留了 `.github/workflows/hugo.yml` 可走 GitHub Pages。

---

## 4. 当前目录文件全景说明（哪些保留 / 哪些清理）

### A. 核心正式文件（必须保留并纳入 Git）

| 路径 | 用途说明 |
| :--- | :--- |
| `hugo.yaml` | 站点总配置（已设 `defaultTheme: dark`、无顶栏图标、菜单与 KaTeX/Fuse 配置；**上线前需替换 `baseURL` 和真实社交链接**） |
| `assets/css/extended/custom.css` | 全站视觉核心样式表（暖炭黑/暖燕麦双主题变量、纸感底纹、居中 Hero、拼贴视差动效、`Collection` 卡片样式） |
| `layouts/partials/home_info.html` | 自定义首页居中纯排版 Hero 模板（含对角拼贴背景 SVG） |
| `layouts/partials/extend_head.html` | 扩展 `<head>` 注入 |
| `layouts/partials/extend_footer.html` | 顶部阅读进度条、`IntersectionObserver` 显现动画与无 View-Transition 浏览器平滑翻页 |
| `layouts/_default/collection.html` | `Collection` 页面模板（三角形 `△` 徽标、分类筛选、**已使用 `relURL` 适配子路径**、已去标题箭头） |
| `data/collection.yaml` | `Collection` 数据源（当前 12 条带外链与本地封面的初筛收藏，后续主要维护这里） |
| `content/posts/hello-kris-zip.md` | 首篇示例文章（含排版、引用、公式与代码块样式示范） |
| `content/about.md` | About 页面（含纯代码可交互手绘拼贴 SVG 与外链占位） |
| `content/collection.md` | 绑定 `collection` 布局的页面入口 |
| `content/archives.md` & `content/search.md` | 归档页与搜索页入口 |
| `static/favicon.svg` | 浏览器标签页极简 `k.` 印记图标 |
| `static/images/collection/*.svg` | 11 张定制画廊风 SVG 封面图（每张约 1KB，与 `data/collection.yaml` 一一对应） |
| `static/images/nature/image4.jpeg` | Ernst Haeckel 1904 硅藻石版画公版图（**正在被 Collection 第 1 条使用，务必保留**） |
| `.github/workflows/hugo.yml` | GitHub Pages 自动部署工作流模板 |
| `.gitignore` & `.gitmodules` | Git 忽略规则与 PaperMod 子模块声明 |
| `themes/PaperMod/` | PaperMod 主题源码目录 |
| `README.md` & `WIKI.md` | 使用说明与本交接文档 |

### B. 本地离线预览文件（仅供对照参考，可保留或部署前移出）

| 路径 | 用途说明 |
| :--- | :--- |
| `preview.html` | **单文件离线高保真交互预览页**。在未安装新版 Hugo 前用于快速敲定全部视觉与交互细节（已同步默认暗色、无 Logo 居中 Hero、全部拼贴细节与 12 张带封面无箭头 `Collection`）。Codex 用正式 Hugo 构建预览时，可以把它作为最终视觉效果的 1:1 参照基准（但不应影响正式站点路由）。 |

### C. 历史迭代遗留 / 建议清理的文件（**推送 GitHub 前务必处理**）

| 路径 | 现状说明 | 处理建议 |
| :--- | :--- | :--- |
| `bin/hugo`（约 105 MB） | 早期下载的旧版 Hugo `v0.145.0` 二进制文件，版本低于 PaperMod 要求的 `>= v0.158.0`，且超过 GitHub 单文件 100MB 限制 | **直接删除整个 `bin/` 目录**，改用系统 `brew install hugo` 或 CI 自动安装新版 Hugo Extended |
| `public/` | 早期测试产生的残缺构建输出（仅含 3 个文件） | **删除**并确认已写入 `.gitignore` |
| `.hugo_build.lock` & `.DS_Store` | Hugo 锁文件与 macOS 系统隐藏文件 | **删除**并加入 `.gitignore` |
| `static/images/image.jpg`（76 KB） | 早期迭代遗留的废弃测试图，当前无任何页面引用 | **建议删除** |
| `static/images/nature/image.jpeg`<br>`static/images/nature/image2.jpeg`<br>`static/images/nature/image3.jpeg` | 早期首页尝试放置的三张自然摄影图（黄铁矿、延龄草、树轮），后来已按主理人要求从首页移除，目前无任何页面引用 | 若确定不再使用可清理（**切记保留同目录下的 `image4.jpeg`**） |

---

## 5. 给 Codex 的交接执行清单

1. **清理仓库与完善 `.gitignore`**
   - 删除 `bin/`、`public/`、`.hugo_build.lock`、`.DS_Store` 以及确认不用的旧图片（保留 `static/images/nature/image4.jpeg` 和 `static/images/collection/*.svg`）。
   - 确保 `.gitignore` 包含 `public/`、`resources/`、`bin/`、`.hugo_build.lock`、`.DS_Store`。
2. **本地校验正式 Hugo 构建**
   - 确认本地安装 Hugo Extended `>= v0.158.0`，运行 `hugo server -D` 逐页检查 `Posts`、`Collection`、`Archive`、`About`，确保样式与 `preview.html` 一致（若发现 Hugo 版样式与 `preview.html` 有细微出入，如文章底部 `article-colophon` 或列表悬停箭头圆点，以 `preview.html` 的视觉表现为准补齐到 `assets/css/extended/custom.css` 和对应模板）。
3. **完善 `Collection` 与个人信息**
   - 按主理人需求继续扩充/精修 `data/collection.yaml` 与 `static/images/collection/`（遵循：必须有权威外链、必须有封面、标题无 `↗` 箭头）。
   - 替换 `hugo.yaml` 与 `content/about.md` 中的占位社交链接（X、小红书、GitHub、Email）。
4. **GitHub 推送与域名上线**
   - 创建/关联 GitHub 仓库并推送代码。
   - 接入 Cloudflare Pages（构建命令 `hugo --minify`，环境变量 `HUGO_VERSION` 设为最新 Extended 版本）或启用 GitHub Pages。
   - 绑定主理人的正式域名，同步更新 `hugo.yaml` 第一行 `baseURL`，验收线上深浅色切换、全站图片加载与 HTTPS。
