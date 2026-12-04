# Week1 实验报告

**github仓库位置**

https://github.com/Eleanor-123-123/work/tree/main

> 姓名：`江姜`  
> 团队：`组五`  
> 提交版本：Final
> 提交日期：`26.12.05`

## 1. 实验任务

本周实验的主要任务是完成 Ubuntu 20.04 开发环境搭建、VS Code 与 C++ 环境配置、Git 基础操作以及 Markdown 实验报告编写。

原任务计划在 Windows 11 实体机上安装 Ubuntu 20.04 双系统。但在实际安装过程中，Ubuntu 20.04 Desktop 图形安装器发生 `UnicodeDecodeError` 并崩溃；随后尝试 Ubuntu 20.04 Server 时，安装界面又无法识别笔记本内置键盘。为了避免继续修改实体硬盘并影响 Windows 数据，我最终改为在 Windows 11 中使用 VMware Workstation Pro 运行 Ubuntu 20.04.6 Desktop 虚拟机。

本次实验的实际任务如下：

1. 下载并安装 VMware Workstation Pro 26H1u1。
2. 下载 Ubuntu 20.04.6 Desktop AMD64 镜像，并在 VMware 中创建 Ubuntu 虚拟机。
3. 在 Ubuntu 中安装 Git、Vim、Curl、C++ 编译工具与 GDB。
4. 安装 VS Code 和 Microsoft C/C++ 扩展。
5. 创建并运行 C++ Hello World 程序。
6. 使用 Git 完成本地仓库初始化、代码提交和 GitHub 上传。
7. 使用 Markdown 编写实验报告，并通过相对路径插入实验截图。

## 2. 实现过程（含主要步骤与截图）

### 2.1 下载并安装 VMware Workstation Pro

我通过 Broadcom 官方 VMware 下载页面获取 VMware Workstation Pro：

```text
https://support.broadcom.com/group/ecx/productdownloads?subfamily=VMware%20Workstation%20Pro&freeDownloads=true
```

在下载页面中依次选择：

```text
VMware Workstation Pro 26H1 for Windows
26H1u1
```

完成 Broadcom 账户登录和合规资料填写后，我勾选 `I agree to the Terms and Conditions`，下载 Windows 安装程序：

```text
VMware-Workstation-Full-26H1u1-25688693.exe
```

安装时保持默认组件，依次完成许可协议确认、驱动安装和软件安装。

### 2.2 下载 Ubuntu 20.04.6 Desktop 镜像

我从 Ubuntu 官方发布页面下载：

```text
ubuntu-20.04.6-desktop-amd64.iso
```

其中，`desktop` 表示该镜像包含图形桌面，`amd64` 表示适用于普通 64 位 Intel 或 AMD 处理器，并不是显卡型号。

### 2.3 创建 Ubuntu 20.04 虚拟机

在 VMware Workstation Pro 中，我创建了名为 `Ubuntu 20.04 Week1` 的虚拟机，并使用 Ubuntu 20.04.6 Desktop ISO 作为安装介质。

虚拟机主要配置如下：

| 项目 | 配置 |
|---|---|
| 客体系统 | Ubuntu 20.04.6 Desktop AMD64 |
| 虚拟机名称 | `Ubuntu 20.04 Week1` |
| 内存 | 4 GB |
| CPU | 2 核 |
| 虚拟硬盘 | 60 GB |
| 网络模式 | NAT |

![VMware 虚拟机硬件设置](../imgs/vmware-settings.png)

启动虚拟机后，我选择 `Install Ubuntu`，完成语言、键盘、时区、用户名和密码设置。在安装类型页面中选择：

```text
Erase disk and install Ubuntu
```

这里清除的是 VMware 创建的 60 GB 虚拟硬盘，不会修改 Windows 的 C、D、E 盘。

安装完成后重新启动虚拟机，Ubuntu 20.04 可以正常进入桌面。

![Ubuntu 20.04 桌面](../imgs/ubuntu-installation.png)

### 2.4 安装 Ubuntu 基础开发工具

进入 Ubuntu 桌面后，我使用快捷键 `Ctrl + Alt + T` 打开终端，首先更新软件列表：

```bash
sudo apt update
```

然后安装本实验需要的工具：

```bash
sudo apt install -y git vim curl build-essential gdb
```

各工具的作用如下：

| 工具 | 作用 |
|---|---|
| `git` | 管理代码版本并连接 GitHub。 |
| `vim` | 在终端中编辑文本文件。 |
| `curl` | 下载资源和测试网络连接。 |
| `build-essential` | 提供 `g++`、Make 等基础编译工具。 |
| `gdb` | 调试 C/C++ 程序。 |

安装完成后，我使用以下命令检查工具版本：

```bash
g++ --version
git --version
```

终端能够正常显示 `g++` 和 Git 的版本信息，说明基础开发工具安装成功。

![C++ 编译器与 Git 版本检查](../imgs/tools-version.png)

### 2.6 安装 VMware 集成工具

为了让虚拟机获得更好的鼠标切换和分辨率调整功能，我安装了 VMware 集成工具：

```bash
sudo apt install -y open-vm-tools open-vm-tools-desktop
sudo reboot
```

重启后，Ubuntu 可以正常适应 VMware 窗口大小，鼠标和键盘也可以在 Windows 与 Ubuntu 之间切换。

### 2.7 安装 VS Code 与 C/C++ 扩展

在 Ubuntu 初始软件推荐页面中，我选择安装 `Code`，随后打开 Visual Studio Code。

在 VS Code 左侧的 Extensions 页面中搜索：

```text
C/C++
```

然后安装 Microsoft 发布的 C/C++ 扩展。

![VS Code 已安装 C/C++ 扩展](../imgs/vscode-cpp-extension.png)

### 2.8 创建并运行 C++ Hello World

我创建了项目文件夹：

```bash
mkdir -p ~/week1-cpp
cd ~/week1-cpp
code .
```

在 VS Code 中新建 `Hello.cpp`。第一次保存时，我曾误将代码内容输入文件名栏，随后将文件名改为正确的：

```text
Hello.cpp
```

程序代码如下：

```cpp
#include <iostream>

int main() {
    std::cout << "Hello,week1!" << std::endl;
    return 0;
}
```

运行配置选择：

```text
C/C++: g++ build and debug active file
```

这里使用 `g++`，因为 `Hello.cpp` 是 C++ 文件；`gcc` 主要用于 C 程序。

也可以在终端中手动编译和运行：

```bash
g++ Hello.cpp -o Hello
./Hello
```

程序输出：

```text
Hello,week1!
```

![Hello World 代码和运行结果](../imgs/hello-world-result.png)

### 2.9 使用 Git 创建本地提交

在 `~/week1-cpp` 目录中初始化 Git 仓库：

```bash
git init
```

配置 Git 用户信息：

```bash
git config --global user.name "Eleanor-123-123"
git config --global user.email "[GitHub 注册邮箱]"
```

将 C++ 源代码加入暂存区并提交：

```bash
git add Hello.cpp
git commit -m "week1 submit"
```

使用以下命令检查被 Git 跟踪的文件和最近一次提交：

```bash
git ls-files
git log --oneline -1
```

检查结果中显示 `Hello.cpp`，最近一次提交信息为：

```text
653ab44 week1 submit
```

说明本地提交已经成功。


### 2.10 将代码上传到 GitHub

我在 GitHub 中创建了公开仓库：

```text
https://github.com/Eleanor-123-123/week1
```

首先将本地分支改为 `main`：

```bash
git branch -M main
```

第一次推送时，已有的 `origin` 错误地指向了不存在的 `week1-cpp.git` 仓库，因此出现 `repository not found`。我使用以下命令将远程地址改为实际创建的 `week1.git`：

```bash
git remote set-url origin https://github.com/Eleanor-123-123/week1.git
git remote -v
```

确认远程地址正确后执行：

```bash
git push -u origin main
```

刷新 GitHub 仓库页面后，可以检查 `Hello.cpp` 和提交信息 `week1 submit`。


### 2.11 编写 Markdown 报告

我在报告所在目录中创建 `imgs` 文件夹，用于统一保存截图：

```text
week1-report/
├── imgs/
│   ├── vmware-settings.png
│   ├── ubuntu-desktop.png
│   ├── tools-version.png
│   ├── vscode-cpp-extension.png
│   └── hello-world-result.png
└── team_name_week1_final.md
```

Markdown 图片代码格式如下：

```md
![图片说明](../imgs/图片文件名.png)
```

例如：

```md
![Hello World 代码和运行结果](../imgs/hello-world-result.png)
```

在 VS Code 中按 `Ctrl + Shift + V` 打开 Markdown 预览，检查图片是否能够正常显示。

## 3. 遇到的问题与解决方法

### 3.1 Ubuntu 20.04 Desktop 安装器崩溃

**问题表现：** 实体机可以进入 Ubuntu 20.04 桌面，但安装器提示内部错误。详情显示 `ubiquity crashed with UnicodeDecodeError in decode()`。

**原因分析：** Ubuntu 20.04 使用的旧版 Ubiquity 安装器在读取实体硬盘或设备信息时遇到不兼容的字符编码，导致 Python 解码失败。

**解决方法：** 停止继续修改实体机磁盘，改用 VMware Workstation Pro 创建标准虚拟硬件环境，再在虚拟机中安装 Ubuntu 20.04.6 Desktop。

### 3.2 Ubuntu 20.04 Server 无法使用内置键盘

**问题表现：** 在 Server 安装器的语言选择页面中，笔记本内置键盘无法响应，并且没有可用的外接键盘。

**原因分析：** Ubuntu 20.04 Server 安装环境中的旧内核可能无法正确识别新电脑的内置输入设备。

**解决方法：** 不再使用 Server 版本，改用 VMware 提供的虚拟键盘和 Ubuntu Desktop 图形环境。

### 3.3 C++ 文件保存方式错误

**问题表现：** 第一次保存时将 `#include <iostream>` 等代码误填入文件名栏，因此程序没有形成正确的 `.cpp` 源文件。

**解决方法：** 将文件保存为 `Hello.cpp`，确认 VS Code 资源管理器和终端 `ls` 命令都能看到该文件，然后使用 `g++` 编译。

### 3.4 VS Code 运行配置选择错误风险

**问题表现：** VS Code 同时提供 `gcc` 和 `g++` 两类运行配置，不确定应选择哪一个。

**原因分析：** `gcc` 主要用于 C 程序，`g++` 用于 C++ 程序。当前文件扩展名为 `.cpp`。

**解决方法：** 选择：

```text
C/C++: g++ build and debug active file
```

### 3.5 Git 没有显示 Hello.cpp

**问题表现：** `git status` 只显示 `.vscode/` 和编译生成的 `Hello`，没有显示 `Hello.cpp`，因此一开始误以为源文件没有被加入 Git。

**原因分析：** `Hello.cpp` 已经被 Git 跟踪并提交；`git status` 默认只显示发生变化的文件，不显示没有变化的已跟踪文件。

**解决方法：** 使用以下命令检查：

```bash
git ls-files
git log --oneline -1
```

结果显示 `Hello.cpp` 和 `week1 submit`，证明提交已经完成。

### 3.6 GitHub 远程仓库地址错误

**问题表现：** 执行 `git push -u origin main` 时提示：

```text
repository not found
```

**原因分析：** 本地已有的 `origin` 指向 `week1-cpp.git`，而实际创建的 GitHub 仓库名称是 `week1`。

**解决方法：** 使用以下命令修改远程地址：

```bash
git remote set-url origin https://github.com/Eleanor-123-123/week1.git
git remote -v
git push -u origin main
```

### 3.7 Markdown 图片无法显示

**问题表现：** Markdown 预览中无法识别图片或直接显示图片代码。

**原因分析：** 图片路径、文件名、扩展名或大小写与实际文件不一致；也可能将 Markdown 图片代码放进了代码块中。

**解决方法：** 将图片放入 `imgs` 文件夹，并使用：

```md
![图片说明](images/图片文件名.png)
```

图片代码前后不要使用三个反引号。通过 `Ctrl + Shift + V` 检查预览结果。

## 4. 总结与心得

通过本周实验，我完成了 Ubuntu 20.04 虚拟开发环境的搭建，并掌握了从软件下载、虚拟机创建、Ubuntu 安装到开发工具配置的完整流程。

在操作过程中，实体机安装 Ubuntu 20.04 先后出现 Ubiquity 字符编码错误和 Server 安装器无法识别内置键盘的问题。这让我认识到旧版操作系统可能无法直接支持新硬件。在这种情况下，我改用 VMware 创建虚拟环境。

在 C++ 部分，我学会了正确创建 `.cpp` 文件、选择 `g++` 编译器，并通过 VS Code 或终端完成程序编译和运行。我也理解了源代码文件 `Hello.cpp` 与编译生成的可执行文件 `Hello` 之间的区别。

在 Git 部分，我掌握了工作区、暂存区、本地提交和远程仓库之间的基本关系。通过 `git ls-files` 和 `git log`，学会了检查文件是否被跟踪以及提交是否成功；通过 `git remote set-url`，解决了远程仓库名称不一致导致的推送错误。

在 Markdown 部分，我掌握了标题、列表、表格、代码块和图片相对路径的使用方法。通过将所有截图统一存放在 `imgs` 文件夹中，可以使报告结构更加清晰，也便于将整个实验目录一起提交。

本次实验不仅完成了 Ubuntu、C++、Git 和 Markdown 的基础学习，也提高了我根据错误信息定位问题、验证原因并调整技术方案的能力。
