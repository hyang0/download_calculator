# 下载速度计算器

一个简单实用的下载速度计算器，使用Python和Tkinter开发。通过输入文件大小和网络速度，快速计算出下载所需的时间。

## 功能特点

- 支持多种文件大小单位（B、KB、MB、GB、TB）
- 支持多种网速单位（Mbps、MB/s、KB/s）
- 自动转换单位并计算准确的下载时间
- 友好的图形用户界面
- 详细的计算结果展示

## 截图

![下载速度计算器截图](screenshots/screenshot.png)

## 安装方法

1. 克隆仓库到本地：

```bash
git clone https://github.com/yourusername/download-calculator.git
cd download-calculator
```

2. 安装依赖：

```bash
pip install -r requirements.txt
```

## 使用方法

运行主程序：

```bash
python download_calculator.py
```

操作步骤：
1. 输入文件大小并选择单位（默认MB）
2. 输入网络速度并选择单位（默认Mbps）
3. 点击"计算"按钮
4. 查看计算结果

## 单位换算说明

- 文件大小单位：1KB = 1024B，1MB = 1024KB，1GB = 1024MB，1TB = 1024GB
- 网速单位：
  - 1Mbps（兆比特/秒）= 1,000,000 比特/秒 = 125,000 字节/秒
  - 1MB/s（兆字节/秒）= 1,048,576 字节/秒
  - 1KB/s（千字节/秒）= 1,024 字节/秒

## 系统要求

- Python 3.6 或更高版本
- Tkinter（Python标准库，通常随Python一起安装）

## 贡献指南

欢迎提交问题和功能请求！如果您想贡献代码：

1. Fork 本仓库
2. 创建您的特性分支 (`git checkout -b feature/amazing-feature`)
3. 提交您的更改 (`git commit -m '添加某某功能'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开一个 Pull Request

## 许可证

本项目采用 MIT 许可证 - 详情请参阅 [LICENSE](LICENSE) 文件