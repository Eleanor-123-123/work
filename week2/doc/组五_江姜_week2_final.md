# Week2 实验报告

> 姓名：江姜　日期：2026.12.09　环境：Ubuntu 20.04、Python 3.8.10、ROS1 Noetic
>
**github仓库位置：**
https://github.com/Eleanor-123-123/work

## 1. 实验任务

本周实验包括：练习 Linux 文件管理、内容搜索、软件安装与进程管理；运行 Python 3 基础程序；在 Ubuntu 20.04 中安装并验证 ROS1 Noetic；创建 Catkin 工作空间和 `beginner_tutorials` 功能包，运行 Hello ROS 节点，并通过 `/chatter` 话题实现发布者与订阅者通信，观察通信图和同名节点现象。

在 Turtlesim 部分，使用键盘控制小海龟，通过 `/turtle1/cmd_vel` 发布速度指令，并编写 `draw_circle.py` 实现画圆。随后练习使用 Launch 文件启动节点，观察命名空间、话题重映射及工作空间环境叠加。附加题中，使用 Launch 文件启动位于 `sim1` 和 `sim2` 命名空间的两个 Turtlesim 实例，分别控制它们，并使用 `rqt_graph` 和 `rqt_plot` 观察运行情况。


## 2. 实现过程

### 任务 1：Linux 基础命令练习

#### 1.1 创建、移动和删除文件

```bash
mkdir -p ~/Week2/task1
```

`mkdir` 创建目录；`-p` 在上级目录不存在时一并创建。此处建立本周任务 1 的操作目录。

```bash
cd ~/Week2/task1
```

`cd` 切换当前目录，后续相对路径都以 `task1` 为起点。

```bash
pwd
```

`pwd` 打印当前工作目录，截图中显示 `/home/eleanor/Week2/task1`。

```bash
touch practice.txt
```

`touch` 创建空文件 `practice.txt`；如果文件已存在，它会更新文件时间。

```bash
ls
```

`ls` 列出当前目录内容，第一次查看时显示 `practice.txt`。

```bash
mkdir backup
```

创建用于保存文件的 `backup` 子目录。

```bash
mv practice.txt backup/
```

`mv` 移动文件，把 `practice.txt` 从当前目录移入 `backup/`。

```bash
ls backup
```

查看子目录，截图中显示 `practice.txt`，证明移动成功。

```bash
rm backup/practice.txt
```

`rm` 删除指定文件；这里删除的是 `backup` 中的练习文件。

```bash
ls backup
```

再次列出 `backup`，未显示文件名，说明练习文件已经删除。

**运行结果：**完成空文件创建、移动和删除，终端中依次验证了文件位置变化。

**实验截图：**终端显示 `touch`、`mv`、`rm` 及前后 `ls` 的结果。

![任务1文件创建、移动与删除](..\imgs\1.png)

#### 1.2 使用 grep 搜索文件内容

```bash
mkdir -p grep_demo/subdir
```

在 `task1` 下建立 `grep_demo` 和其中的 `subdir`；`-p` 允许一次创建两级目录。

```bash
printf 'Linux basics\nROS node\nPython script\n' > grep_demo/notes.txt
```

`printf` 输出指定文本；`\n` 是换行符；`>` 把输出写入 `notes.txt`（已有文件会被覆盖）。该文件第 2 行为 `ROS node`。

```bash
printf 'first line\nROS topic\n' > grep_demo/subdir/details.txt
```

同样创建子目录中的 `details.txt`，其第 2 行为 `ROS topic`。

```bash
grep -n 'ROS' grep_demo/notes.txt
```

`grep` 查找包含 `ROS` 的行；`-n` 在匹配结果前显示行号；这条命令只查找指定的 `notes.txt`。

```bash
grep -rn 'ROS' grep_demo
```

`-r` 递归查找目录及子目录中的文件；`-n` 显示行号。截图中的结果分别为 `grep_demo/subdir/details.txt:2:ROS topic` 和 `grep_demo/notes.txt:2:ROS node`。搜索结果的显示顺序不影响结论。

**运行结果：**两个文件都在第 2 行匹配到 `ROS`。

![任务1 grep 指定文件与递归搜索结果](..\imgs\2.png)

#### 1.3 安装并验证 tree 软件

```bash
sudo apt install tree
```

`sudo` 以管理员权限执行命令；`apt install` 从软件源安装 `tree`。输入密码时终端不显示字符；截图中第一次密码输入错误，随后重试并完成安装。

```bash
dpkg -l | grep tree
```

`dpkg -l` 列出软件包及其安装状态；`|` 把左侧输出传给右侧；`grep tree` 筛选含 `tree` 的行。截图中 `tree` 的状态为 `ii`，版本为 `1.8.0-1`。

```bash
tree grep_demo
```

`tree` 用树形结构显示目录层级。终端显示 `notes.txt` 和 `subdir/details.txt`，并统计 `1 directory, 2 files`。

**运行结果：**软件安装成功，`dpkg` 和 `tree` 的输出均可验证。

![任务1 安装 tree、dpkg 验证及目录结构](..\imgs\3.png)

#### 1.4 查看并终止进程

```bash
sleep 300 &
```

`sleep 300` 让进程等待 300 秒；`&` 让进程在后台运行，终端仍可继续输入命令。

```bash
ps -p $! -o pid,comm
```

`ps` 查看进程；`-p $!` 只查询这个终端最近启动的后台进程，其中 `$!` 是它的进程号；`-o pid,comm` 只显示 PID 和命令名称。截图中显示 `sleep` 进程，PID 为 `122984`。

```bash
kill $!
```

`kill` 向指定 PID 发送终止信号，此处终止刚启动的后台 `sleep`。

```bash
ps -p $! -o pid,comm
```

再次检查同一 PID。截图中不再显示 `sleep` 行，随后终端出现 `[1]+ Terminated sleep 300`，表明该后台作业结束。

**运行结果：**终止前能查到 `sleep`，终止后查不到。

![任务1 使用 ps 和 kill 查看并终止进程](..\imgs\4.png)

### 任务 2：Python 基础编程练习

```bash
mkdir -p ~/Week2/task2
```

创建任务 2 目录；`-p` 允许上级目录已存在。

```bash
cd ~/Week2/task2
```

进入保存 Python 程序的目录。

```bash
python3 --version
```

检查系统中的 Python 3 版本。截图显示 `Python 3.8.10`。

#### 2.1 问候语程序

```bash
nano hello.py
```

用 `nano` 新建并编辑 `hello.py`。程序使用 `print()` 输出 `Hello, Python!`。

```bash
python3 hello.py
```

`python3` 启动 Python 解释器并执行指定文件。截图中的实际输出为 `Hello, Python!`。

![任务2 Python 版本与 hello.py 运行结果](..\imgs\5.png)

#### 2.2 两整数求和程序

```bash
nano sum.py
```

创建并编辑 `sum.py`。程序分别用 `input()` 接收两个输入，用 `int()` 转换成整数，计算相加结果，再用 `print()` 输出。

```bash
python3 sum.py
```

运行求和程序；每次运行时按提示依次输入两个整数。实际进行了两组测试：

| 第一次输入 | 第二次输入 | 实际输出 |
| ---: | ---: | ---: |
| 2 | 3 | 5 |
| -2 | 5 | 3 |

**运行结果：**正整数和含负整数的两组输入都得到正确的求和结果。提交源码为 `task2/hello.py` 和 `task2/sum.py`。

![任务2 sum.py 的两组输入与实际输出](..\imgs\6.png)

### 任务 3：ROS1 Noetic 安装与验证

#### 3.1 安装前检查与配置软件源

```bash
ls /opt/ros
```

查看常见的 ROS 安装目录。安装前截图提示该目录不存在。

```bash
echo "$ROS_DISTRO"
```

`echo` 打印变量值；`$ROS_DISTRO` 表示当前终端所加载的 ROS 发行版。安装前未显示发行版名称。

```bash
command -v roscore
```

检查当前环境是否能找到 `roscore` 命令；安装前没有输出路径。

![任务3 安装前检查：没有 ROS 目录、发行版变量和 roscore 命令](..\imgs\7.png)

```bash
sudo apt update
```

更新软件包索引，以便 `apt` 获取可安装软件包的信息。

```bash
sudo apt install curl
```

安装或确认 `curl` 可用，用于获取 ROS 软件源配置文件。

安装过程中使用 `curl` 下载 `ros-apt-source` 安装包，并通过 `sudo apt install /tmp/ros-apt-source.deb` 安装；该步骤把 ROS 软件源加入系统。随后执行 `sudo apt update`，终端出现来自 `packages.ros.org` 的软件包索引。

![任务3 更新 apt、安装 curl 并配置 ROS 软件源](..\imgs\8.png)

```bash
apt-cache policy ros-noetic-desktop-full
```

`apt-cache policy` 查询该软件包的候选版本和来源；截图显示 ROS 软件源提供 `ros-noetic-desktop-full`。

![任务3 更新 ROS 软件包索引并检查候选版本](..\imgs\9.png)

```bash
sudo apt install ros-noetic-desktop-full
```

安装 ROS Noetic 桌面完整版。安装结束后的截图显示多个 `ros-noetic-*` 软件包完成 `Setting up`，并且 `/opt/ros/noetic` 下出现 `bin`、`etc`、`lib`、`setup.bash` 等文件。

![任务3 开始安装 ros-noetic-desktop-full](..\imgs\10.jpg)

![任务3 软件包安装结束并检查 opt/ros/noetic 目录](..\imgs\11.jpg)

#### 3.2 加载环境并检查命令

```bash
source /opt/ros/noetic/setup.bash
```

`source` 在当前终端执行环境配置脚本，把 ROS 的程序和变量加入当前终端环境。

```bash
echo "$ROS_DISTRO"
```

安装并加载后，截图显示 `noetic`。

```bash
command -v roscore
```

再次定位命令；截图显示 `/opt/ros/noetic/bin/roscore`。

```bash
printenv | grep '^ROS_'
```

`printenv` 列出环境变量；`grep '^ROS_'` 筛选名称以 `ROS_` 开头的变量。截图中包括 `ROS_VERSION=1`、`ROS_ROOT=/opt/ros/noetic/share/ros`、`ROS_DISTRO=noetic` 等。

```bash
echo 'source /opt/ros/noetic/setup.bash' >> ~/.bashrc
```

`>>` 把文字追加到当前用户的 `~/.bashrc`，让新开的 Bash 终端自动加载 ROS 环境；添加前应确认文件中没有同一行，避免重复。

```bash
tail -n 1 ~/.bashrc
```

`tail -n 1` 显示文件最后一行。截图显示追加的 `source /opt/ros/noetic/setup.bash`。

![任务3 加载 Noetic 环境并检查 ROS 变量](..\imgs\12.jpg)

![任务3 将 setup.bash 写入 bashrc 并验证最后一行](..\imgs\13.jpg)

#### 3.3 初始化 rosdep 并验证 ROS Master

```bash
sudo apt install python3-rosdep
```

安装用于处理 ROS 依赖的 `rosdep` 工具。

```bash
sudo rosdep init
```

初始化 rosdep 软件源列表。截图显示写入 `/etc/ros/rosdep/sources.list.d/20-default.list`。

```bash
rosdep update --rosdistro=noetic --include-eol-distros
```

`rosdep update` 更新依赖索引；`--rosdistro=noetic` 指定当前发行版；`--include-eol-distros` 允许更新已经结束维护的发行版数据。首次网络连接到 `raw.githubusercontent.com` 时出现 `Connection reset by peer`；再次执行后，终端显示 `updated cache in /home/eleanor/.ros/rosdep/sources.cache`。

![任务3 rosdep 初始化、首次网络错误和随后更新成功](..\imgs\15.jpg)

```bash
roscore
```

启动 ROS Master。截图显示 `ROS_MASTER_URI=http://ubuntu:11311/`、`/rosdistro: noetic`，并启动 `/rosout` 服务。该命令要在单独终端保持运行。

```bash
rosnode list
```

在另一个终端列出当前 ROS 节点。截图显示 `/rosout`，说明该终端能够连接运行中的 Master。

**运行结果：**ROS 环境、rosdep 缓存和 Master 均得到验证。

![任务3 rosnode list 显示 rosout](..\imgs\14.jpg)

`roscore` 正在运行的窗口还出现在下文任务 4 的三终端通信截图中。

### 任务 4：Catkin 工作空间、功能包和通信节点

#### 4.1 创建并构建工作空间

```bash
mkdir -p ~/catkin_ws/src
```

`mkdir` 用于创建目录；`-p` 可以同时创建不存在的上级目录。这里创建 Catkin 工作空间及其源码目录 `src`。

```bash
cd ~/catkin_ws
```

`cd` 将当前目录切换到工作空间根目录。

```bash
catkin_make
```

`catkin_make` 构建工作空间。终端显示构建文件写入 `/home/eleanor/catkin_ws/build`，并生成 `build`、`devel`、`src` 目录。

```bash
source devel/setup.bash
```

`source` 在当前终端加载工作空间环境，使 ROS 能够查找其中的功能包。

```bash
echo "$ROS_PACKAGE_PATH"
```

`echo` 输出环境变量的值；`ROS_PACKAGE_PATH` 是 ROS 搜索功能包的路径。实际输出包含 `/home/eleanor/catkin_ws/src` 和 `/opt/ros/noetic/share`。

```bash
ls
```

`ls` 列出当前目录内容，实际显示 `build`、`devel` 和 `src`。

**运行结果：**Catkin 工作空间创建并构建成功。

![任务4.1 工作空间构建及环境检查](..\imgs\16.jpg)

#### 4.2 创建 beginner_tutorials 功能包

```bash
cd ~/catkin_ws/src
```

进入工作空间的源码目录，新建的功能包应保存在这里。

```bash
catkin_create_pkg beginner_tutorials rospy std_msgs geometry_msgs
```

`catkin_create_pkg` 创建 ROS 功能包；`beginner_tutorials` 是包名；`rospy`、`std_msgs` 和 `geometry_msgs` 是创建时声明的依赖。终端显示创建了 `package.xml`、`CMakeLists.txt` 和 `src` 目录。

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

三条命令依次返回工作空间、构建新增的功能包、加载构建后的环境。

```bash
rospack find beginner_tutorials
```

`rospack find` 查找指定功能包的路径。实际输出为 `/home/eleanor/catkin_ws/src/beginner_tutorials`。

```bash
ls ~/catkin_ws/src/beginner_tutorials
```

查看功能包文件，终端显示 `CMakeLists.txt`、`package.xml` 和 `src`。

**运行结果：**功能包创建成功，并能通过 `rospack find` 找到。

![任务4.2 创建并查找 beginner_tutorials 功能包](..\imgs\17.jpg)

#### 4.3 编写并运行 Hello ROS 节点

```bash
cd ~/catkin_ws/src/beginner_tutorials
```

进入功能包目录。

```bash
mkdir -p scripts
```

创建保存 Python 节点脚本的 `scripts` 目录。

```bash
nano scripts/hello_ros.py
```

使用 `nano` 编辑器编写节点。脚本以 Python 3 的 shebang 开头，调用 `rospy.init_node()` 初始化节点，并使用 `rospy.loginfo()` 输出 `Hello, ROS!`。

```bash
chmod +x scripts/hello_ros.py
```

`chmod +x` 为脚本添加可执行权限。

```bash
ls -l scripts/hello_ros.py
```

`ls -l` 显示文件权限；截图中的权限包含 `x`，说明脚本可以执行。

```bash
rosrun beginner_tutorials hello_ros.py
```

`rosrun` 根据功能包名和脚本名运行节点。实际输出包含 `Hello, ROS!`。

**运行结果：**Hello ROS 节点成功执行。

![任务4.3 Hello ROS 节点运行结果](..\imgs\18.jpg)

#### 4.4 编写发布者和订阅者

```bash
nano scripts/talker.py
```

编辑发布者程序。程序通过 `rospy.Publisher('chatter', String, queue_size=10)` 创建发布者，向 `chatter` 话题发送 `String` 消息；`rospy.Rate(10)` 控制发布频率；`rospy.is_shutdown()` 用于判断节点是否应结束循环。

```bash
nano scripts/listener.py
```

编辑订阅者程序。程序使用 `rospy.Subscriber('chatter', String, callback)` 订阅消息，通过回调函数打印收到的内容，并使用 `rospy.spin()` 保持节点运行。

```bash
chmod +x scripts/talker.py
chmod +x scripts/listener.py
```

两条命令分别为发布者和订阅者脚本添加可执行权限。

##### 配置 CMakeLists.txt

```bash
nano ~/catkin_ws/src/beginner_tutorials/CMakeLists.txt
```

打开功能包的构建配置文件，在文件末尾加入：

```cmake
catkin_install_python(PROGRAMS
  scripts/hello_ros.py
  scripts/talker.py
  scripts/listener.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```

`catkin_install_python` 登记需要安装的 Python 脚本；`PROGRAMS` 后面列出三个脚本；`DESTINATION` 指定功能包可执行文件的目标目录。

```bash
tail -n 7 ~/catkin_ws/src/beginner_tutorials/CMakeLists.txt
```

`tail` 查看文件末尾；`-n 7` 表示显示最后七行。实际结果显示新增的 `catkin_install_python` 配置。

```bash
cd ~/catkin_ws
catkin_make
```

返回工作空间并重新构建。构建日志显示为 `hello_ros.py`、`talker.py` 和 `listener.py` 创建了开发空间中的执行入口，随后输出 `Configuring done`、`Generating done`。

**运行结果：**`CMakeLists.txt` 配置生效，工作空间重新构建成功。

![任务4.4 CMakeLists.txt 最终配置和构建结果](..\imgs\19.jpg)

```bash
grep -n -A5 'catkin_install_python' ~/catkin_ws/src/beginner_tutorials/CMakeLists.txt
```

`grep` 查找指定文字；`-n` 显示行号；`-A5` 同时显示匹配行之后的五行。输出中前一处是文件原有、以 `#` 开头的注释示例；第 207 行开始的配置没有 `#`，是实际生效的配置。

```bash
cd ~/catkin_ws
catkin_make
source devel/setup.bash
```

再次确认构建没有报错，并加载工作空间环境。

![任务4.4 检查实际生效的安装配置](..\imgs\20.jpg)

##### 运行消息发布与订阅

在第一个终端运行：

```bash
roscore
```

`roscore` 启动 ROS Master，为节点注册和发现提供服务。运行期间保持该终端打开。

在第二个终端运行：

```bash
source ~/catkin_ws/devel/setup.bash
rosrun beginner_tutorials talker.py
```

第一条命令加载工作空间环境；第二条命令启动发布者，持续输出 `hello world` 消息。

在第三个终端运行：

```bash
source ~/catkin_ws/devel/setup.bash
rosrun beginner_tutorials listener.py
```

加载环境后启动订阅者，持续接收并打印消息。

**运行结果：**发布者输出 `hello world ...`，订阅者输出 `I heard: [hello world ...]`，说明两个节点能够通过 `/chatter` 话题通信。

![任务4.4 talker 持续发布消息](..\imgs\21.jpg)

![任务4.4 talker 运行及按 Ctrl+C 结束的记录](..\imgs\22.jpg)

![任务4.4 roscore、talker 和 listener 同时运行](..\imgs\23.jpg)

##### 使用 rqt_graph 查看通信关系

保持 `roscore`、`talker` 和 `listener` 运行，在另一个终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

加载包含 `beginner_tutorials` 功能包的工作空间环境。

```bash
export ROS_MASTER_URI=http://localhost:11311
```

`export` 为当前终端设置环境变量；`ROS_MASTER_URI` 指定要连接的 ROS Master 地址。本次在同一台 Ubuntu 虚拟机中使用 `localhost:11311`。

```bash
rqt_graph
```

打开 ROS 通信关系图。截图中的图形窗口选择了 `Nodes only` 视图，显示 `talker` 节点指向 `listener` 节点，连接线标注 `/chatter`。节点名称末尾的数字来自脚本使用的匿名节点名称。

**运行结果：**通信图显示 `talker → /chatter → listener` 的发布与订阅关系。

![任务4.4 rqt_graph 通信图](..\imgs\24.jpg)

##### 观察 listener 节点重名现象

先停止原有的订阅者，再编辑其源码：

```bash
nano ~/catkin_ws/src/beginner_tutorials/scripts/listener.py
```

将原来的：

```python
rospy.init_node("listener", anonymous=True)
```

暂时修改为：

```python
rospy.init_node("listener")
```

删除 `anonymous=True` 后，运行该脚本的实例使用固定节点名 `/listener`。

分别在两个终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
rosrun beginner_tutorials listener.py
```

`source` 加载工作空间环境；`rosrun` 启动一个名为 `/listener` 的节点。第二个终端再次执行相同命令，用于观察节点名称相同时的情况。

**实际观察：**截图中右侧终端显示 `shutdown request: [/listener] Reason: new node registered with same name`，随后返回命令提示符；左侧终端没有显示退出提示。因此，这张截图能够证明发生了同名节点冲突，但不能写成“截图证明第一个 listener 已退出”。实验时右侧的 `talker` 已按 `Ctrl+C` 停止，所以左侧也没有新的接收日志。

![任务4.4 两个同名 listener 的实验截图](..\imgs\25.jpg)

**一句话记录：**去掉 `anonymous=True` 后启动第二个同名 `listener`，截图中右侧实例收到同名节点的关闭请求并退出，左侧实例未显示退出提示。

实验后应把最终提交的 `listener.py` 恢复为：

```python
rospy.init_node("listener", anonymous=True)
```
### 任务 5：Turtlesim 小乌龟基础

本任务使用一个 Turtlesim 仿真实例，依次完成键盘控制、终端话题控制和 Python 程序画圆。

#### 5.1 使用键盘控制小乌龟

在终端一执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

`source` 加载任务 4 创建的 Catkin 工作空间环境。

```bash
roscore
```

`roscore` 启动 ROS Master。若已有终端正在运行 `roscore`，不需要再次启动；保持运行中的终端打开。

在终端二执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

让当前终端能够找到 ROS 功能包和命令。

```bash
rosrun turtlesim turtlesim_node
```

`rosrun` 运行指定功能包中的节点；`turtlesim` 是功能包名，`turtlesim_node` 是小乌龟仿真节点。运行后应出现 Turtlesim 图形窗口。

在终端三执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

加载工作空间环境。

```bash
rosrun turtlesim turtle_teleop_key
```

启动键盘控制节点。点击**终端三**使其获得输入焦点，再按方向键控制小乌龟。完成后在终端三按 `Ctrl+C` 退出键盘控制节点，保留 `roscore` 和 Turtlesim 窗口。

**实际运行结果：

![任务5.1 键盘控制小乌龟](..\imgs\26.jpg)

#### 5.2 查询话题并使用终端发送速度指令

保持 `roscore` 和 Turtlesim 窗口运行。在另一个终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

加载当前工作空间环境。

```bash
rostopic list
```

`rostopic list` 列出当前 ROS 系统中的话题。查找 `/turtle1/cmd_vel` 和 `/turtle1/pose`：前者用于接收速度指令，后者用于发布小乌龟的位置和朝向。

```bash
rostopic info /turtle1/cmd_vel
```

`rostopic info` 显示指定话题的消息类型、发布者和订阅者。记录 `/turtle1/cmd_vel` 的消息类型，并检查 Turtlesim 节点是否订阅该话题。

确认 5.1 的键盘控制节点已退出后，执行：

```bash
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

命令各部分的含义如下：

- `rostopic pub`：向话题发布消息。
- `-r 2`：以每秒 2 次的频率持续发布。
- `/turtle1/cmd_vel`：接收速度指令的话题完整名称。
- `geometry_msgs/Twist`：速度指令使用的消息类型。
- `linear.x: 1.0`：设置向前的线速度。
- `angular.z: 0.0`：设置转向角速度为零。
- 其余分量为 `0.0`：不设置其他方向的运动速度。

观察小乌龟移动后，在发布命令所在的终端按 `Ctrl+C` 停止发送。开始 5.3 前，应确认这条发布命令已经停止。

**速度话题名称：**`/turtle1/cmd_vel`。

**消息类型：**`geometry_msgs/Twist`。提交前与本机 `rostopic info` 的实际输出核对。

**实际运行结果：**
 
![任务5.2 从终端发布速度指令](..\imgs\27.jpg)


#### 5.3 编写 Python 节点控制小乌龟画圆

保持 `roscore` 和 Turtlesim 仿真窗口运行，并确认 5.2 的终端发布命令已停止。

```bash
cd ~/catkin_ws/src/beginner_tutorials
```

进入任务 4 已创建的 `beginner_tutorials` 功能包。

```bash
nano scripts/draw_circle.py
```

使用 `nano` 创建并编辑画圆节点，写入以下代码：

```python
#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist


def main():
    rospy.init_node("draw_circle", anonymous=True)

    publisher = rospy.Publisher(
        "/turtle1/cmd_vel",
        Twist,
        queue_size=10
    )

    rate = rospy.Rate(10)
    command = Twist()
    command.linear.x = 1.0
    command.angular.z = 1.0

    rospy.loginfo("Drawing a circle...")

    while not rospy.is_shutdown():
        publisher.publish(command)
        rate.sleep()


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
```

代码各部分的含义如下：

- `#!/usr/bin/env python3`：指定使用 Python 3 运行脚本。
- `import rospy`：导入 ROS 的 Python 接口。
- `Twist`：表示线速度和角速度的消息类型。
- `rospy.init_node(...)`：初始化画圆节点。
- `rospy.Publisher(...)`：创建向 `/turtle1/cmd_vel` 发布消息的发布者。
- `queue_size=10`：设置发布消息的发送队列大小。
- `rospy.Rate(10)`：将发布频率设为每秒 10 次。
- `command.linear.x = 1.0`：设置非零的前进速度。
- `command.angular.z = 1.0`：设置非零的转向角速度。
- `while not rospy.is_shutdown()`：节点运行时持续发布速度指令；按 `Ctrl+C` 后停止。
- `rate.sleep()`：按设定频率等待，再进行下一次发布。

保存脚本后执行：

```bash
chmod +x scripts/draw_circle.py
```

`chmod +x` 为脚本增加可执行权限。

```bash
nano CMakeLists.txt
```

打开功能包的 `CMakeLists.txt`，在任务 4 已添加的 `catkin_install_python` 配置中加入 `scripts/draw_circle.py`。该部分应为：

```cmake
catkin_install_python(PROGRAMS
  scripts/hello_ros.py
  scripts/talker.py
  scripts/listener.py
  scripts/draw_circle.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```

新增的一行将画圆脚本登记为本功能包的 Python 可执行程序。

```bash
cd ~/catkin_ws
```

返回工作空间根目录。

```bash
catkin_make
```

根据修改后的 `CMakeLists.txt` 重新构建工作空间。

```bash
source devel/setup.bash
```

加载重新构建后的工作空间环境。

```bash
rosrun beginner_tutorials draw_circle.py
```

启动画圆节点，观察 Turtlesim 窗口中的轨迹。截图完成后按 `Ctrl+C` 结束程序。

**实际运行结果：**[填写终端是否显示 `Drawing a circle...`、小乌龟是否形成圆形轨迹，以及实际遇到的问题。]

**提交源码：**`beginner_tutorials/scripts/draw_circle.py`。

![任务5.3 Python 程序控制小乌龟画圆](..\imgs\28.jpg)

### 任务 6：Launch 文件与命名空间入门

本部分记录任务书“教学内容”中的 Launch、命名空间、话题重映射以及工作空间叠加。任务书没有把它单列为必交实训任务；这里作为补充实操记录。

#### 6.1 编写 Launch 文件启动两个节点

先结束任务 5 中单独启动的 `draw_circle.py` 和 `turtlesim_node`，避免后续同时运行两个小乌龟仿真实例。

```bash
cd ~/catkin_ws/src/beginner_tutorials
```

进入已有功能包。

```bash
mkdir -p launch
```

`mkdir -p` 创建保存 Launch 文件的 `launch` 目录。

```bash
nano launch/turtle_circle.launch
```

使用 `nano` 创建并编辑 Launch 文件，写入：

```xml
<launch>
  <group ns="sim_demo">
    <node
      pkg="turtlesim"
      type="turtlesim_node"
      name="turtlesim"
      output="screen" />
  </group>

  <node
    pkg="beginner_tutorials"
    type="draw_circle.py"
    name="circle_controller"
    output="screen">
    <remap
      from="/turtle1/cmd_vel"
      to="/sim_demo/turtle1/cmd_vel" />
  </node>
</launch>
```

Launch 文件各部分的含义如下：

- `<launch>`：Launch 文件的根标签。
- `<group ns="sim_demo">`：给组内的 Turtlesim 节点设置 `sim_demo` 命名空间。
- 第一个 `<node>`：启动 `turtlesim` 功能包中的 `turtlesim_node`。
- 第二个 `<node>`：启动任务 5 编写的 `draw_circle.py`。
- `pkg`：节点所属的功能包。
- `type`：要运行的可执行文件名称。
- `name`：节点运行时使用的名称。
- `output="screen"`：将节点输出显示在启动 Launch 文件的终端。
- `<remap>`：把画圆程序发布的 `/turtle1/cmd_vel` 重映射到 `/sim_demo/turtle1/cmd_vel`，使它能控制位于 `sim_demo` 命名空间中的小乌龟。

![任务6.1 Launch 文件内容](..\imgs\29.jpg)

#### 6.2 运行 Launch 文件并验证节点与话题

在终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

加载包含 `beginner_tutorials` 功能包的工作空间环境。

```bash
roslaunch beginner_tutorials turtle_circle.launch
```

`roslaunch` 根据指定的功能包名和 Launch 文件名启动其中配置的节点。本文件将启动一个 Turtlesim 仿真实例和一个画圆节点。运行时保持该终端打开。

在另一个终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

让新终端也能使用当前工作空间中的功能包。

```bash
rosnode list
```

`rosnode list` 显示当前运行的 ROS 节点。检查实际输出中是否包含 Turtlesim 节点和画圆节点。

```bash
rostopic list
```

`rostopic list` 列出运行中的话题。检查是否出现 `/sim_demo/turtle1/cmd_vel` 和 `/sim_demo/turtle1/pose`。

```bash
rostopic info /sim_demo/turtle1/cmd_vel
```

查看命名空间中的速度话题，检查其消息类型、发布节点和订阅节点。通过实际输出判断画圆程序的速度消息是否发送到了命名空间中的 Turtlesim 节点。

**实际运行结果：**
![任务6.2 使用 roslaunch 启动两个节点](..\imgs\30.jpg)

完成观察后，在运行 `roslaunch` 的终端按 `Ctrl+C` 结束两个节点。

#### 6.3 理解工作空间叠加

打开一个新终端，先执行：

```bash
source /opt/ros/noetic/setup.bash
```

加载系统安装的 ROS Noetic 环境。`/opt/ros/noetic` 是系统 ROS 的安装位置。

```bash
echo "$ROS_PACKAGE_PATH"
```

查看此时 ROS 搜索功能包的路径，记录实际输出。

随后执行：

```bash
source ~/catkin_ws/devel/setup.bash
```

在系统 ROS 环境之上加载自己的 Catkin 工作空间，这称为工作空间叠加。

```bash
echo "$ROS_PACKAGE_PATH"
```

再次查看功能包搜索路径。对比加载工作空间前后的输出，检查是否新增了 `/home/eleanor/catkin_ws/src`。

```bash
rospack find beginner_tutorials
```

查找自己创建的功能包。若输出 `/home/eleanor/catkin_ws/src/beginner_tutorials`，说明当前终端能够找到叠加工作空间中的功能包。

**实际运行结果：**[填写两次 `ROS_PACKAGE_PATH` 的实际输出，以及 `rospack find` 的结果。]

**截图位置 6.3：**

![任务6.3 加载 Catkin 工作空间并检查叠加路径](..\imgs\31.jpg)

### 附加题：多乌龟控制与通信可视化

**实验目的：**用一个 Launch 文件启动两个带不同命名空间的 Turtlesim 实例，分别控制两只乌龟，并查看通信关系和速度曲线。

#### 1. 创建并运行 Launch 文件

```bash
source ~/catkin_ws/devel/setup.bash
```

`source` 加载 Catkin 工作空间环境。

```bash
cd ~/catkin_ws/src/beginner_tutorials
mkdir -p launch
nano launch/two_turtles.launch
```

`cd` 进入已有功能包；`mkdir -p` 创建 `launch` 目录；`nano` 新建并编辑 Launch 文件。文件内容如下：

```xml
<launch>
  <group ns="sim1">
    <node pkg="turtlesim"
          type="turtlesim_node"
          name="turtlesim"
          output="screen" />
  </group>

  <group ns="sim2">
    <node pkg="turtlesim"
          type="turtlesim_node"
          name="turtlesim"
          output="screen" />
  </group>
</launch>
```

`<group ns="sim1">` 和 `<group ns="sim2">` 分别给两个仿真实例设置命名空间；每个 `<node>` 启动一个 `turtlesim_node`。源码文件为 `beginner_tutorials/launch/two_turtles.launch`。

```bash
roslaunch beginner_tutorials two_turtles.launch
```

`roslaunch` 按 Launch 文件中的配置启动两个 Turtlesim 实例。

**实际运行结果：**[填写两个仿真窗口是否成功打开。]

> **截图 1：**插入两个 Turtlesim 窗口与 Launch 运行终端同框的截图。  
> ![两个 Turtlesim 实例](..\imgs\32.jpg)

#### 2. 确认命名空间与速度话题

在另一个终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
rostopic list
```

第一条命令加载工作空间环境；`rostopic list` 列出当前话题。根据实际输出核对以下对应关系：

| 命名空间 | 速度话题 | 位置话题 |
| --- | --- | --- |
| `sim1` | `/sim1/turtle1/cmd_vel` | `/sim1/turtle1/pose` |
| `sim2` | `/sim2/turtle1/cmd_vel` | `/sim2/turtle1/pose` |

**实际查询结果：**[如终端显示的名称与表格不同，在这里按实际输出修改。]

#### 3. 分别控制两只乌龟

先执行：

```bash
rostopic pub -r 2 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 0.5, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.5}}'
```

`rostopic pub` 发布速度消息；`-r 2` 表示每秒发布两次；目标话题是 `sim1` 的 `/sim1/turtle1/cmd_vel`。`linear.x` 设置前进速度，`angular.z` 设置转向速度。

**第一次观察：**[填写 `sim1` 和 `sim2` 两个窗口各自的运动情况。]

> **截图 2：**插入控制 `sim1` 的完整命令及两个窗口的截图。  
> ![单独控制 sim1](..\imgs\33.jpg)

在该终端按 `Ctrl+C` 停止发送，再执行：

```bash
rostopic pub -r 2 /sim2/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 0.8, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -0.5}}'
```

这次只向 `sim2` 的速度话题发布指令；负的 `angular.z` 设置了相反的转向方向。

**第二次观察：**[填写 `sim1` 和 `sim2` 两个窗口各自的运动情况。]

> **截图 3：**插入控制 `sim2` 的完整命令及两个窗口的截图。  
![单独控制 sim2](..\imgs\34.jpg)

**独立控制验证：**[根据上述两次观察，说明向一个实例发送速度指令时，另一个实例是否跟着运动。]

#### 4. 使用 rqt_graph 查看通信关系

分别保持向 `sim1` 和 `sim2` 发布速度指令的终端运行。在新终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
rqt_graph
```

`source` 加载工作空间环境；`rqt_graph` 打开节点与话题通信图。在窗口中选择显示节点及话题的视图并刷新，查找两个发布节点分别连接到哪个速度话题和 Turtlesim 节点。

**实际运行结果：**[填写通信图中显示的两条连接关系。]

> **截图 4：**插入能看清两个实例通信关系的 `rqt_graph` 截图。  
 ![双乌龟通信关系图](..\imgs\35.jpg)

#### 5. 使用 rqt_plot 绘制线速度曲线

保持向 `sim1` 发布 `linear.x = 0.5` 的命令运行，在新终端执行：

```bash
source ~/catkin_ws/devel/setup.bash
rqt_plot /sim1/turtle1/cmd_vel/linear/x
```

`rqt_plot` 绘制数值随时间变化的曲线；`/linear/x` 指定速度消息中的前进线速度。若没有出现曲线，在图形窗口的 Topic 输入框中填写相同路径并点击 `+`。

等待几秒后，停止原先向 `sim1` 发布速度的命令，再运行：

```bash
rostopic pub -r 2 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.5}}'
```

这次把 `sim1` 的线速度从 `0.5` 改为 `1.0`，用于观察曲线的变化。

**实际运行结果：**[填写 `rqt_plot` 中实际显示的速度变化。]

>**截图 5：**插入包含话题名称和线速度变化曲线的 `rqt_plot` 截图。  
![sim1 线速度变化曲线](..\imgs\36.jpg)

#### 6. 附加题小结

本实验的两个命名空间分别为 `sim1` 和 `sim2`；对应速度话题分别为 `/sim1/turtle1/cmd_vel` 和 `/sim2/turtle1/cmd_vel`。[根据实际操作，补充一句验证两只乌龟能够被单独控制的方法及结果。]

提交材料包括 `two_turtles.launch` 源码和上述 **5 张**截图。完成后停止速度发布命令，关闭 `rqt_graph`、`rqt_plot`，最后在 Launch 终端按 `Ctrl+C`。

## 3. 遇到的问题与解决方法

1. **安装 `tree` 时首次输入管理员密码失败。**终端提示 `Sorry, try again.`。重新输入正确密码后安装成功，再通过 `dpkg -l | grep tree` 确认安装状态为 `ii`。

2. **安装前找不到 ROS 目录和命令。**`ls /opt/ros` 提示目录不存在，`command -v roscore` 没有输出。配置 ROS 软件源、安装 Noetic 并加载 `/opt/ros/noetic/setup.bash` 后，`ROS_DISTRO` 显示 `noetic`，终端也能找到 `roscore`。

3. **首次更新 rosdep 时网络连接中断。**终端出现 `Connection reset by peer`。重新执行 `rosdep update --rosdistro=noetic --include-eol-distros` 后，缓存更新成功。

4. **首次运行 `listener.py` 时无法连接 ROS Master。**终端提示 `Unable to register with master node [http://localhost:11311]`。保持 `roscore` 运行，并在不同终端分别启动 `talker.py` 和 `listener.py` 后，订阅者持续输出 `I heard: [hello world ...]`。

5. **检查 `CMakeLists.txt` 时看到两处 `catkin_install_python`。**使用 `grep -n -A5` 检查后发现，前一处是以 `#` 开头的注释示例，后一处才是实际生效的配置。确认脚本列在生效配置中，再运行 `catkin_make`，构建成功。

6. **运行两个同名 `listener` 时发生节点名称冲突。**去掉 `anonymous=True` 后，截图中右侧终端显示 `shutdown request: [/listener] Reason: new node registered with same name` 并退出；左侧终端未显示退出提示。因此只记录截图能够证明的同名冲突现象，不能据此断定第一个实例已经退出。实验后提交的源码应恢复 `anonymous=True`。

7. **小乌龟直行时撞到仿真窗口边界。**任务 5 的终端持续显示 `Oh no! I hit the wall!`，窗口中的轨迹也延伸到了边缘。原因是 `rostopic pub -r 2` 持续发送前进速度，而小乌龟接近边界后无法继续前进。完成直行观察和截图后，我按 `Ctrl+C` 停止发布，再运行画圆节点；画圆节点输出了 `Drawing a circle...`，窗口中出现圆形轨迹。

8. **运行任务 6 的 Launch 文件时，系统中还有先前启动的仿真节点。**`rosnode list` 同时显示 `/turtlesim` 和 `/sim_demo/turtlesim`，`rostopic list` 也同时包含原始话题与 `/sim_demo/` 下的话题。这说明先前单独启动的 Turtlesim 当时仍在运行。虽然 `rostopic info /sim_demo/turtle1/cmd_vel` 已确认发布者为 `/circle_controller`、订阅者为 `/sim_demo/turtlesim`，但若需要截图只显示 Launch 启动的实例，应先在旧终端按 `Ctrl+C`，再重新运行 Launch 文件。

9. **查看线速度曲线时出现界面提示。**`rqt_plot` 终端显示 `Tight layout not applied` 和 `topic already subscribed`。截图中的曲线仍正常显示，线速度保持在约 `0.5`；其中 `topic already subscribed` 表示同一话题已加入图表，无需重复添加。当前截图没有显示把线速度改为 `1.0` 后的变化，因此不能将它描述为“速度从 0.5 上升到 1.0”。

## 4. 总结与心得

任务 1 中，我练习了 Linux 文件操作、`grep` 搜索、软件安装验证以及进程管理。任务 2 中，我运行了 Python 问候语和整数求和程序，并用两组输入检查了求和结果。任务 3 中，我完成 ROS Noetic 的安装和环境配置，通过 `roscore`、`rosnode list` 和环境变量检查了运行状态。

任务 4 中，我创建并构建了 Catkin 工作空间和 `beginner_tutorials` 功能包，运行 Hello ROS 节点，并通过 `/chatter` 完成 `talker` 与 `listener` 之间的消息通信。通信图帮助我看清发布者、话题和订阅者之间的关系；同名节点实验让我认识到节点名称冲突会影响程序运行。

任务 5 中，我使用键盘和 `rostopic pub` 控制小乌龟，通过 `rostopic info` 确认 `/turtle1/cmd_vel` 使用 `geometry_msgs/Twist` 消息。随后编写并运行 `draw_circle.py`，终端输出 `Drawing a circle...`，仿真窗口中出现圆形轨迹。直行时撞墙的现象也让我理解了持续发布速度指令与仿真边界之间的关系。

任务 6 中，我使用 Launch 文件同时启动 `/sim_demo/turtlesim` 和 `/circle_controller`。通过 `rostopic info /sim_demo/turtle1/cmd_vel`，我看到画圆节点发布速度指令，命名空间中的 Turtlesim 节点订阅该指令。比较加载环境前后的 `ROS_PACKAGE_PATH`，我也观察到自己的 `catkin_ws/src` 被加入 ROS 功能包搜索路径。

附加题中，我用一个 Launch 文件启动了 `sim1` 和 `sim2` 两个 Turtlesim 实例。分别向 `/sim1/turtle1/cmd_vel` 和 `/sim2/turtle1/cmd_vel` 发布指令时，对应窗口中的乌龟分别产生运动轨迹；`rqt_graph` 显示两条速度话题各自连接到对应的仿真节点。`rqt_plot` 显示了 `/sim1/turtle1/cmd_vel/linear/x` 随时间保持在约 `0.5` 的曲线。若要展示速度数值变化，还需在保持绘图窗口运行时改变发布值并补拍截图。