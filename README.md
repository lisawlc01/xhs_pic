# 小红书图文素材自动化生成脚本

## 1. 项目简介

这是一个自动化脚本，旨在根据提供的文本内容，生成符合小红书风格的图文素材。通过利用预设的 HTML 模板和 CSS 样式，脚本将生成高质量的图片，并将其打包成一个 ZIP 文件。

## 2. 功能特性

*   **多模板支持**：支持生成三种不同风格的图片（图片1、图片2、图片3），每种风格对应不同的布局和样式。
*   **内容自定义**：通过修改 `input.md` 文件，灵活传入图片所需的文本内容。
*   **像素级模仿**：通过精细调整 HTML 和 CSS，力求像素级还原目标图片效果。
*   **自动化输出**：自动生成图片文件并打包成 ZIP 压缩包。

## 3. 前提条件

在运行脚本之前，请确保您的系统满足以下条件：

*   **Python 3.x**：脚本使用 Python 编写。
*   **Playwright 库**：用于浏览器自动化和截图。

## 4. 环境设置

### 4.1 安装 Playwright

如果您尚未安装 Playwright，请打开终端或命令行工具，并执行以下命令：

```bash
pip3 install playwright
playwright install
```
*   `pip3 install playwright`：安装 Playwright Python 库。
*   `playwright install`：安装 Playwright 所需的浏览器驱动（如 Chromium）。

## 5. 项目结构

项目文件位于 `/Users/lisa/Desktop/Gemini Cli/xiaohongshu_automation/` 目录下，结构如下：

```
xiaohongshu_automation/
├── templates/              # 存放 HTML 模板和 CSS 样式文件
│   ├── template.html       # 用于生成图片1的 HTML 模板
│   ├── style.css           # 用于生成图片1的 CSS 样式
│   ├── template_simple.html# 用于生成图片2和3的 HTML 模板
│   └── style_simple.css    # 用于生成图片2和3的 CSS 样式
├── scripts/                # 存放核心的 Python 自动化脚本
│   └── main.py
├── output/                 # 脚本生成的图片和 ZIP 文件将存放于此
├── assets/                 # 存放输入文件 input.md
└── user_manual.md          # 用户操作手册
```

## 6. 脚本使用

脚本 `main.py` 现在直接从 `assets/input.md` 文件中读取内容来生成图片1、图片2和图片3。

### 6.1 准备 `input.md` 文件

请确保 `/Users/lisa/Desktop/Gemini Cli/xiaohongshu_automation/assets/input.md` 文件存在，并按照以下格式准备内容：

```markdown
## 第一个参数：
图片1标题|||图片1正文内容

## 第二个参数：
图片2正文内容

## 第三个参数：
图片3正文内容
```

**内容格式说明：**

*   **`## 第一个参数：`**：用于生成 **图片1** 的内容。
    *   请使用 `|||` 作为分隔符，前半部分是标题，后半部分是正文。
    *   内容可以是包含 HTML 标签（如 `<strong>`）的字符串。
    *   **示例**：`不是所有的业务都需要SOP|||哈喽，我是大康。在我给老板们的SOP培训中，"<strong>如何确定哪些流程需要SOP？</strong>"这个议题频频出现。今天，我想和大家聊聊这背后的关键点。这是一个至关重要的问题，因为有效的SOP可以提高工作效率、确保一致性，并降低风险。但如何确定哪些流程需要SOP呢？让我来为大家提供一些观点和建议。"`
*   **`## 第二个参数：`**：用于生成 **图片2** 的内容。
    *   内容可以是包含 HTML 标签（如 `<p>`, `<strong>`, `<ol>`, `<li>`）的字符串。
    *   **示例**：`<p class="intro-bold">首先，要明白SOP并不是必须适用于所有流程。通常，你可以考虑以下因素来确定哪些流程需要SOP：</p><ol><li>复杂性：复杂的流程通常更容易出错，<strong>需要更多的协调和管理</strong>。这些流程通常是SOP的候选者，因为SOP可以帮助明确步骤和责任。</li><li>关键性：如果某个流程对于你的业务至关重要，任何错误都可能导致严重问题，那么这个流程通常也适合SOP。<strong>SOP可以降低风险</strong>。</li><li>标准化：如果流程具有<strong>一定的标准化程度</strong>，即它的步骤在不同时间和不同情况下基本相同，那么SOP可以更容易编写和执行。</li><li>培训需求：如果某个流程需要员工进行培训，那么编写SOP可以成为<strong>培训工具</strong>，帮助员工更容易掌握流程。</li><li>可度量性：流程是否可以量化和测量？如果是，那么SOP可以帮助你<strong>收集数据和度量流程的效率</strong>。</li></ol>`
*   **`## 第三个参数：`**：用于生成 **图片3** 的内容。
    *   内容可以是包含 HTML 标签（如 `<p>`, `<strong>`）的字符串。
    *   **示例**：`<p>6. 历史问题：如果某个流程经常出现问题或错误，那么编写SOP可以帮助你<strong>解决这些问题，确保将来不再出现</strong>。</p><p>在确定哪些流程需要SOP时，你可以先进行一项流程审查，识别关键流程，并分析其复杂性和历史问题。然后，为这些流程编写SOP，确保员工明白如何执行它们，并将它们纳入公司的标准实践中。</p><p>最后，要记住，SOP不是一成不变的，它们需要不断更新和改进以适应变化的<strong>需求</strong>。因此，在制定SOP后，定期审查和更新它们是<strong>至关重要</strong>的。</p><p>我，大康，每天都在与SOP打交道，这是我管理中的一大秘诀。你们有什么想法或疑问吗？期待在评论区听到你们的声音！</p>`

**重要提示**：请确保 `input.md` 中的 HTML 标签和转义字符正确无误。

### 6.2 运行脚本

打开终端或命令行工具，导航到 `/Users/lisa/Desktop/Gemini Cli/xiaohongshu_automation/` 目录，然后执行以下命令：

```bash
python3 scripts/main.py
```

## 7. 输出结果

脚本运行成功后，所有生成的图片（`image_01.png`, `image_02.png`, `image_03.png`）以及一个包含它们的 ZIP 文件 (`xiaohongshu_images.zip`) 将存放于 `xiaohongshu_automation/output/` 目录中。

## 8. 自定义与高级用法

### 8.1 修改图片样式

*   **图片1样式**：修改 `xiaohongshu_automation/templates/style.css` 文件。
*   **图片2和3样式**：修改 `xiaohongshu_automation/templates/style_simple.css` 文件。

这两个 CSS 文件中包含了所有字体、颜色、间距、布局等样式定义。您可以根据需要调整这些值，以达到更精确的像素级模仿效果。

### 8.2 修改 HTML 模板

*   **图片1模板**：修改 `xiaohongshu_automation/templates/template.html` 文件。
*   **图片2和3模板**：修改 `xiaohongshu_automation/templates/template_simple.html` 文件。

如果您需要改变图片的整体结构或添加/移除元素，可以修改相应的 HTML 模板。请注意，修改 HTML 模板可能需要同时调整 `main.py` 中 `generate_image` 函数的文本注入逻辑，以匹配新的元素选择器。

## 9. 故障排除

*   **Playwright 错误**：如果遇到 Playwright 相关的错误，请确保已正确安装 Playwright 库和浏览器驱动 (`pip3 install playwright` 和 `playwright install`)。
*   **文字不显示/排版错误**：请检查相应的 CSS 文件，确保字体大小、行高、颜色、间距和 `overflow` 属性设置正确。
*   **文件未找到**：请检查 `templates/` 目录下的 HTML 和 CSS 文件是否存在。

---

```
