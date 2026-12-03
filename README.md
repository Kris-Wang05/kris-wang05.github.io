# kris.zip

> tech, nature and art

基于 **Hugo + PaperMod** 深度定制的**深黑棕（Espresso Dark）暗色调**个人博客，融合胶囊导航、圆形按钮、苹果风格大圆角卡片、书卷衬线正文与丝滑微动效。

## 立即查看视觉效果

直接双击打开 [preview.html](./preview.html)，无需任何环境即可在浏览器里预览：
- 深黑棕默认暗色调（`#141413`，无蓝色偏色）与浅色暖岩模式一键切换
- 胶囊按钮 + 圆形图标 + 大圆角卡片 + 几何圆环/圆角方框的组合层次
- 宋体/衬线中文正文、斜体衬线 Slogan、无衬线导航与等宽元数据的多字体层次
- 丝滑滚动渐显、行悬停滑动反馈与顶部极细阅读进度条

## 在本地启动完整 Hugo 站点

`themes/PaperMod` 已经拉取就绪（最新版 PaperMod 要求 Hugo Extended `>= v0.158.0`）。在终端运行：

```bash
# 1. 安装最新版 Hugo Extended（推荐通过 Homebrew）
brew install hugo

# 2. 进入博客目录并启动本地实时预览
cd "/Users/kris/research/个人博客&网址"
hugo server -D
```

启动后在浏览器打开 `http://localhost:1313` 即可看到完整的动态站点（含归档、标签、搜索和文章页）。

## 日常定制与发布

- **写新文章**：在 `content/posts/` 下新建 `.md` 文件（参考 `hello-kris-zip.md`）。
- **替换社交链接**：修改 `hugo.yaml` 中的 `socialIcons` 与 `content/about.md`。
- **替换 Logo**：将你的矢量 Logo 覆盖 `static/favicon.svg`。
- **自动部署上线**：推送到 GitHub 仓库后，可直接使用已配置好的 `.github/workflows/hugo.yml` 部署到 GitHub Pages，或在 Cloudflare Pages 关联仓库自动构建。
