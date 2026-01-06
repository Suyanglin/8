# Web服务器实验项目

## 项目简介

这是一个Web服务器安装配置与简单网页制作的实验项目,包含基础HTML页面和个人网页。

## 项目结构

```
web-project/
├── index.html              # 主页 - 展示各种HTML标签(默认页面)
├── personal.html           # 个人页面
├── about.html              # 关于页面(包含Word文档链接)
├── images/                 # 图片资源目录(文件夹1)
├── media/                  # 多媒体资源目录(可选)
├── documents/              # 文档资源目录(文件夹2)
│   └── 实验报告模板.doc    # Word文档
├── server_config.py        # 自定义服务器配置脚本
├── tests/                  # 测试脚本目录
└── README.md              # 本文件
```

## 环境要求

- Python 3.x (已验证: Python 3.12.1)
- 现代Web浏览器(Chrome, Firefox, Safari等)

## 启动服务器

### 方法1: 使用Python内置HTTP服务器(推荐)

```bash
# 进入项目目录
cd web-project

# 启动服务器(默认端口8000)
python3 -m http.server

# 或指定端口8080
python3 -m http.server 8080
```

### 方法2: 使用自定义服务器脚本

```bash
python3 server_config.py
```

## 访问网页

启动服务器后,在浏览器中访问:

- 主页(默认页面): http://localhost:8080/ 或 http://localhost:8080/index.html
- 个人页面: http://localhost:8080/personal.html
- 关于页面: http://localhost:8080/about.html

## 实现的功能

- [x] Web服务器配置和启动
- [x] HTML基础结构
- [x] 文本格式化(粗体、斜体、标题等)
- [x] 颜色和样式控制
- [x] 图片和多媒体嵌入
- [x] 超链接和导航
- [x] 动态效果(滚动文字等)
- [x] 个人网页制作
- [x] 至少3个网页(index.html, personal.html, about.html)
- [x] 两个文件夹(images/, documents/)
- [x] Word文档链接(实验报告模板.doc)
- [x] 网页间互相跳转(导航菜单)
- [x] 默认页面设置(index.html)

## 学习资源

- [W3School HTML教程](http://www.w3school.com.cn/)
- [MDN Web文档](https://developer.mozilla.org/zh-CN/)

## 注意事项

1. 确保所有文件使用UTF-8编码保存
2. 图片和多媒体文件路径使用相对路径
3. 测试时使用浏览器开发者工具(F12)检查错误
4. 服务器运行时按Ctrl+C停止

## 作者

实验学生

## 更新日期

2026-01-06
