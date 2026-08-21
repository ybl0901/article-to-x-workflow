# article-to-x-workflow

公众号文章 → X（Twitter）发布工作流。

源文章：《我用 AI 搭建的内容工作流：从口播到全平台分发》（公众号「杨望川」）
原文：https://mp.weixin.qq.com/s/9nJ9O0GNyUmO_rOHavkCug

## 仓库内容

| 文件 | 说明 |
|------|------|
| `x_article.md` | X 长文源稿（Markdown），9 张配图以内联引用方式嵌入 `img/` |
| `img/` | 10 张配图（img01–img09 为正文内联，img10 为封面图，建议作 X 文章封面） |
| `x_article_preview.html` | 自包含预览（图片 base64 内嵌），可直接浏览器打开查看效果 |
| `posting_guide.md` | X 文章发布步骤、图片插入位置对照、Thread 备选方案 |
| `build_preview.py` | 由 `x_article.md` 重新生成 `x_article_preview.html` 的脚本 |

## 用法

1. 用浏览器打开 `x_article_preview.html` 确认排版与图片顺序。
2. 将 `x_article.md` 配合 [article-tools](https://github.com/eternityspring/article-tools) 的 `md-to-x.html` 生成 X 排版：
   - 在 `md-to-x` 扩展里选择本仓库目录作为**图片根目录**（扩展会解析 `img/img01_…png` 并自动上传）。
   - 封面图单独用 `img/img10_封面图.jpg` 上传。
3. 或直接全选 `x_article_preview.html` 页面内容，粘贴进 X 文章编辑器（段落/标题/加粗/引用/代码块基本保留）。

## 注意

- `x_article.md` 中的图片为相对路径 `img/...`，因此该 Markdown 必须与 `img/` 同目录才能正确解析。
- 发布前检查两个外链：`https://www.wxtype.top/`、`https://www.wechatsync.com/` 以及公众号原文链接可点击。
