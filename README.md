# 黄师傅的《科学与人文》

这是一个可阅读、可浏览的个人思想档案馆，部署目标为 GitHub Pages。

## 页面

- `/` 首页：人文、科技与精选手记入口
- `/notes/` 十年手记：1071 篇记录，支持精选/全部/按年浏览与全文展开
- `/humanities/` 思想食堂、课程档案馆、游学与行走
- `/science/` 科技总览与非常深科技视频索引
- `/archive/` 2015—2026 十年档案
- `/about/` 黄师傅个人故事

## 本地预览

```bash
python3 -m http.server 8000
```

访问 `http://127.0.0.1:8000/`。

## 更新十年手记

源文件为仓库根目录的 `黄师傅十年手记.docx`。更新后运行：

```bash
python3 scripts/extract_notes.py
```

脚本会重建 `notes/data.json`。源 Word 文档是编辑素材，不需要随网站公开发布。
