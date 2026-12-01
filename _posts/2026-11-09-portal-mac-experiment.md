---
layout: post
title: 智能音箱等无屏设备如何连接需网页登录的 Wi-Fi？树莓派 MAC 实验
subtitle: 看懂设备与场景，准备好物品，再按顺序做一次实验
date: 2026-11-09
author: Kevin
header-img: img/portal-mac/devices.webp
header-mask: 0.58
catalog: true
section: 实践复盘
permalink: /2026/11/09/portal-mac-experiment/
description: 以智能音箱等无屏设备为例，说明为什么用树莓派操作配网，以及如何理解可配置的 Wi-Fi MAC 地址在网页认证兼容性实验中的作用。
tags:
- 树莓派
- 网络实践
- Linux
---
在校园宿舍、酒店、长租公寓等场景中，有些 Wi-Fi 网络允许设备先连接无线网络，但访问互联网前还要打开浏览器完成一次网页登录。这类网页通常称为 **Portal 认证页**。

手机和笔记本电脑有浏览器，可以输入账号、验证码或确认条款；智能音箱、摄像头、扫地机器人等无屏设备，通常只能通过手机 App 配置 Wi-Fi，未必能自己打开 Portal 页面。

本文介绍一个基于树莓派的**临时 MAC / Portal 兼容性实验**：在获得网络管理方许可、并且设备属于本人或已获授权的前提下，使用树莓派临时配置为目标设备的 Wi-Fi MAC，由用户本人完成 Portal 登录，再恢复树莓派原始网络配置，最后单独验证目标设备能否联网。

> **重要边界：** 这不是绕过网络认证的方法，也不保证认证会话能够转移。网络可能同时绑定 IP 地址、接入点会话、账号或其他信息。必须在获准的网络中测试；不要模拟他人设备，也不要在两个设备同时在线时使用相同 MAC。

**项目与 v0.4.0 候选版本：**

- [GitHub 项目源码](https://github.com/Xplore-LAB/portal-mac-experiment)
- [v0.4.0 更新分支](https://github.com/Xplore-LAB/portal-mac-experiment/tree/release/v0.4.0)
- [v0.4.0 Pull Request #1](https://github.com/Xplore-LAB/portal-mac-experiment/pull/1)
- [下载 v0.4.0 完整源码 ZIP](https://github.com/Xplore-LAB/portal-mac-experiment/archive/refs/heads/release/v0.4.0.zip)
- [下载 Debian 安装包](https://raw.githubusercontent.com/Xplore-LAB/portal-mac-experiment/release/v0.4.0/xplore-wifi-assistant_0.4.0_all.deb)
- [下载单文件桌面启动器](https://raw.githubusercontent.com/Xplore-LAB/portal-mac-experiment/release/v0.4.0/xplore-wifi-assistant.sh)

**版本状态：** v0.4.0 当前位于独立分支并等待 PR 合并，尚未发布正式 GitHub Release。以上下载链接指向该候选分支。离线测试已覆盖部分程序逻辑；实际无线驱动、Portal 策略和认证会话继承仍需在目标树莓派和获准网络中验证。

<style>
.post-container .portal-figure { margin: 30px 0; }
.post-container .portal-figure img { width: 100%; height: auto; margin: 0 auto; border-radius: 12px; }
.post-container .portal-figure figcaption { margin-top: 10px; color: #6a737d; font-size: 14px; line-height: 1.65; text-align: center; }
.post-container .portal-figure--steps { max-width: 560px; margin-left: auto; margin-right: auto; }
.post-container table { display: table; table-layout: fixed; width: 100%; }
.post-container table th, .post-container table td,
.post-container .table-responsive table.table th,
.post-container .table-responsive table.table td { white-space: normal; overflow-wrap: anywhere; vertical-align: top; }
</style>

## 一、哪些设备和网络场景适用？

常见的无屏或缺少完整浏览器的设备包括：

- **智能音箱：** 通过厂商 App 设置 Wi-Fi，联网后使用音乐、天气、语音服务。
- **Wi-Fi 摄像头：** 通过 App 配置网络和远程查看。
- **扫地机器人：** 通过 App 远程控制、查看清扫记录。
- **智能插座、灯泡等：** 通过 Wi-Fi 连接并使用远程功能。

本实验针对的网络是：**Wi-Fi 链路本身可以连接，之后再通过网页 Portal 登录才能访问互联网**。如果网络本身需要 WPA2/WPA3 密码，先确认树莓派能够正常连接；未经管理员配置的 802.1X / WPA-Enterprise 网络不属于本工具自动配置范围。

先确认学校、酒店或场地方是否提供 IoT 设备登记、专用网络或官方接入方案。若有，优先使用官方方法。

## 二、需要准备什么？

| 物品 | 用途 |
|---|---|
| 树莓派及电源 | 运行配网助手和临时 MAC 实验 |
| 已安装 Raspberry Pi OS 的存储卡 | 启动树莓派 |
| 目标设备 | 实验结束后验证联网情况 |
| 手机及设备 App（按需） | 查看设备信息、获取 Wi-Fi MAC |
| 显示器、键盘、鼠标（可选） | 在树莓派本机操作 |
| 电脑、网线或私人路由器（无屏时） | 建立独立管理连接 |
| 目标 Wi-Fi 名称（SSID） | 选择待测试网络 |
| 网络方允许使用的个人账号 | 由用户本人完成 Portal 登录 |

<figure class="portal-figure">
  <img src="/img/portal-mac/equipment.webp" alt="准备物品示意：树莓派、电源、存储卡、电脑、网线、手机和目标智能设备" width="1536" height="1024" loading="lazy" decoding="async">
  <figcaption>准备物品示意。电脑和网线用于远程操作；也可以改用本地显示器与键盘。AI 生成插图。</figcaption>
</figure>

## 三、第一步：获取目标设备的 Wi-Fi MAC

![Wi-Fi 网络扫描与选择](/img/portal-mac/ui-01-wifi-scan.svg)

## 三、第一步：获取目标设备的 Wi-Fi MAC

MAC 地址是网络接口的硬件/链路层标识，常见格式为 `AA:BB:CC:DD:EE:FF`。它与 `192.168.1.20` 这样的 IP 地址不同。

建议按以下方式查找：

1. **设备配套 App：** 打开设备详情、设备信息或网络信息页面，查找 Wi-Fi MAC / WLAN MAC。
2. **私人路由器设备列表：** 让设备连接自己的路由器，在客户端列表中识别设备并查看 MAC。
3. **个人热点辅助识别：** 临时让设备连接个人热点，再查看热点已连接设备列表。部分手机热点不显示 MAC，因此不保证适用。
4. **官方设备登记入口：** 如果网络管理方提供登记页面，按其指引查看或登记设备地址。

注意区分 Wi-Fi MAC、蓝牙 MAC 和以太网 MAC。部分设备启用“私有地址 / 随机 MAC”，可能对不同 SSID 使用不同地址，应尽量确认它在目标网络上实际使用的地址。不要把真实 MAC 发布到公开截图或日志。

## 四、第二步：准备树莓派的操作通道

核心原则：**测试用 Wi-Fi 与管理连接应分开。** 实验会重新关联树莓派无线接口；如果 SSH 本身也通过这张无线网卡维持，切换后连接就可能断开。

### 方式 A：有显示器

将树莓派接上 HDMI 显示器、键盘和鼠标，进入 Raspberry Pi OS 桌面。Portal 登录可以直接在树莓派浏览器完成。这是最直观的方式。

### 方式 B：无显示器，通过独立有线 SSH（推荐）

1. 树莓派网口 `eth0` 接私人路由器 LAN，电脑连接同一私人管理网络；或者按[连接指南](https://github.com/Xplore-LAB/portal-mac-experiment/blob/release/v0.4.0/docs/connection-methods.md)配置电脑与树莓派网线直连。
2. 从路由器设备列表或已配置的静态地址找到树莓派 IP。
3. Windows PowerShell 连接：

```powershell
ssh youruser@192.168.88.2
```

将 `youruser` 和 IP 替换为实际用户名及地址。连接成功后，在树莓派检查 Windows 客户端的回程路由：

```bash
ip route get <Windows电脑IP>
```

结果应走 `eth0` 等独立管理接口，而不是待切换的 `wlan0`。仅仅插上网线并不能证明 SSH 一定走有线，必须检查实际路由。

### 方式 C：无显示器，使用 VNC

如果安装的是带图形桌面的 Raspberry Pi OS，并且已建立独立有线管理网络，可以启用兼容的远程桌面服务，通过 Windows VNC Viewer 操作树莓派桌面和浏览器。Raspberry Pi OS Lite 没有图形桌面，不能直接使用这种方式。详细说明见[树莓派连接指南](https://github.com/Xplore-LAB/portal-mac-experiment/blob/release/v0.4.0/docs/connection-methods.md)。

### 完全没有显示器，也没有初始 SSH 怎么办？

如果树莓派尚未初始化，可以使用 Raspberry Pi Imager 在写入系统时预设用户名、密码、SSH 和个人热点/私人路由器 Wi-Fi。**写入系统镜像会清空目标存储卡**，已有系统和数据应先备份。若已有系统没有启用 SSH、密码未知且无法通过任何方式操作，仍需先借用显示器键盘或请设备管理者协助；单凭网线不能自动接管一台尚未配置的树莓派。

## 五、第三步：安装 Xplore Wi-Fi Assistant v0.4.0

v0.4.0 候选版包含两种主要使用方式：

### Raspberry Pi OS Desktop（图形界面）

将源码 ZIP 解压到树莓派，在项目目录执行：

```bash
sudo apt install ./xplore-wifi-assistant_0.4.0_all.deb
```

安装后，从桌面应用菜单启动 **Xplore 配网助手**，也可以运行：

```bash
xplore-wifi-assistant
```

也可以使用单文件桌面启动器：

```bash
bash xplore-wifi-assistant.sh
```

单文件启动器要求在树莓派图形桌面中由当前普通用户运行，不要使用 `sudo bash` 启动图形程序。缺少依赖时按启动器提示处理。

### Raspberry Pi OS Lite（无桌面 CLI）

在解压后的项目根目录运行：

```bash
sudo bash headless/install.sh
```

安装器会检查 Python、iproute2、wpa_supplicant 和 curl，并安装开机恢复服务。传统 Bullseye 后端还要求 `dhcpcd` 正在运行。该安装器不会为了兼容 Bullseye 强行安装或启用 NetworkManager。

## 六、第四步：一次性填写参数并启动实验

![目标 MAC 与实验参数填写]( /img/portal-mac/ui-02-mac-settings.svg )

## 六、第四步：一次性填写参数并启动实验

<figure class="portal-figure portal-figure--steps">
  <img src="/img/portal-mac/handoff.svg?v=2" alt="无屏设备缺少网页登录入口。用树莓派观察网页认证与设备 MAC 的关系，再单独检查音箱的在线功能。" width="520" height="364" loading="lazy" decoding="async">
  <figcaption>树莓派的认证状态和音箱的联网结果需要分别验证。</figcaption>
</figure>

### GUI 操作

![自动实验执行状态]( /img/portal-mac/ui-03-experiment-progress.svg )

### GUI 操作

1. 打开“连接网络”页，扫描并连接目标 Wi-Fi。
2. 打开“设备登记”页，在“临时 MAC 认证实验”区域输入目标设备的 Wi-Fi MAC。
3. 设置检测超时，默认 180 秒。
4. 勾选三项确认：已获得网络管理方许可；目标设备已关闭 Wi-Fi；当前使用本机终端或独立管理连接。
5. 点击“一键开始（自动检测并恢复）”，按系统授权提示完成管理员授权。
6. 程序备份原始网络状态、临时切换 MAC、重新连接目标 Wi-Fi，并检查 MAC、关联状态和 IP。
7. 浏览器尝试打开 `http://neverssl.com` 触发 Portal 跳转。确认是网络方官方认证页面后，由本人输入账号、密码或验证码。
8. 程序后台持续检测实验无线接口的外网连通性；检测成功或超时后，自动恢复树莓派原始 MAC 和网络连接。

开始实验前，树莓派必须已经在普通配网页连接目标 Wi-Fi。GUI 不会自动猜测 SSID，也不会代替用户配置企业 Wi-Fi 认证参数。

### CLI 一键运行

Raspberry Pi OS Lite 已安装后，先确保树莓派已经连接目标 Wi-Fi，再运行：

```bash
xplore-mac-experiment run \
  --target-mac AA:BB:CC:DD:EE:FF \
  --ssid 'YOUR_PORTAL_WIFI' \
  --timeout 180
```

默认自动选择已连接的无线接口；需要指定接口时可以增加 `--iface wlan0`。CLI 检测超时范围为 15–3600 秒，默认 180 秒。程序会交互询问授权、目标设备离线和管理链路安全确认。Portal 登录仍由用户本人完成。

## 七、无桌面环境如何打开 Portal？

Raspberry Pi OS Lite 没有本地图形浏览器。若网络管理方允许使用 SSH 隧道进行本人账户认证，可通过独立有线 SSH 管理链路，让 Windows Firefox 经树莓派发起浏览器请求。

首先，实验启动后在树莓派检查公网路由：

```bash
ip -4 route get 1.1.1.1
```

需要确认实际浏览器流量经由实验 Wi-Fi（例如 `dev wlan0`）。如果默认路由经由管理网口 `eth0`，SOCKS 浏览器请求可能走错出口；还应检查 Portal 认证主机的具体路由。

在 Windows 另开 PowerShell：

```powershell
ssh -N -D 127.0.0.1:1080 youruser@192.168.88.2
```

在 Firefox 网络设置中选择 SOCKS v5，主机 `127.0.0.1`、端口 `1080)，启用代理 DNS（如有该选项）。访问 `http://neverssl.com`，确认跳转到可信的网络官方 Portal 页面后，由本人完成登录。

认证后关闭 SOCKS 隧道，并恢复 Firefox 原有代理设置。若网络禁止代理、路由出口无法确认或 Portal 无法正常访问，应停止此方法。完整说明见[连接方式文档](https://github.com/Xplore-LAB/portal-mac-experiment/blob/release/v0.4.0/docs/connection-methods.md)。

## 八、自动检测究竟判断什么？

程序使用 `curl --interface <无线接口>` 访问三个公开连通性探测点：Google 204、Android 204 和 Apple Success 页面。至少 2/3 个探测点在连续两轮成功，才报告实验接口具备外网连通性。

这是启发式检测，不是 Portal 服务端认证 API。网络可能屏蔽探测域名、代理 HTTP 请求、配置白名单，或采用不同的路由策略。因此：

- **探测成功**：说明树莓派实验接口可以访问这些探测点，不证明目标设备能够继承会话。
- **探测超时**：表示在限定时间内无法确认，不能直接解释为 Portal 登录失败。
- **超时或取消**：程序会尝试恢复原始网络配置，避免树莓派长期占用目标 MAC。

## 九、恢复、常见问题与结果判断

![原始网络配置恢复结果]( /img/portal-mac/ui-04-restore-success.svg )

## 九、恢复、常见问题与结果判断

自动工作流在检测成功、超时或取消时都会尝试恢复。手动维护命令：

```bash
xplore-mac-experiment status
xplore-mac-experiment restore
```

Debian 包和 headless 安装器会安装 systemd 开机恢复服务。若恢复失败，状态文件会保留；不要删除状态文件，也不要启动下一次实验。

| 现象 | 排查方向 |
|---|---|
| 找不到无线网卡 | 检查 `iw dev`、`ip -br link`、`rfkill list` 及无线驱动 |
| Bullseye 显示 NetworkManager inactive | 传统网络栈下这是正常情况；检查 `wpa_supplicant` 和 `dhcpcd` 是否运行 |
| Wi-Fi 扫描失败 | 检查 `wpa_cli -i wlan0 status`、控制接口权限及用户组 |
| MAC 修改失败 | 可能是芯片/驱动不支持，不要强行刷驱动或改系统注册表 |
| SSH 管理链路风险提示 | 使用本机终端或独立有线 SSH |
| 浏览器没有跳转 Portal | 检查目标 Wi-Fi、HTTP 触发页和实际出口路由 |
| Portal 探测超时 | 网络可能屏蔽探测点；检查本人登录状态，程序会先恢复 |
| 恢复失败 | 保留状态文件，执行 `status` 查看并重试 `restore` |

实验结果需要分开记录：

| 验证项 | 能说明什么 |
|---|---|
| 树莓派实际 MAC 等于目标 MAC | 临时 MAC 修改生效 |
| 树莓派关联 Wi-Fi 并取得 IP | 无线关联及 DHCP 成功 |
| 树莓派经实验接口访问外网 | 本次树莓派网络认证/连通性达到探测条件 |
| 树莓派恢复原 MAC 和连接 | 临时实验退出完成 |
| 目标设备重新连接后可访问互联网 | 本次观察到目标设备可以联网 |
| 目标设备重启后仍可联网 | 本次重启后的状态仍有效；认证有效期仍由网络方决定 |

## 十、隐私、安全与验证边界

- 只在网络管理方许可的网络和本人/获授权设备上使用。
- 目标设备在实验期间必须关闭 Wi-Fi，避免重复 MAC。
- 不要在唯一的无线 SSH 管理链路上切换该无线接口。
- 程序不采集 Portal 账号、密码、Cookie 或 Token。
- 恢复状态文件位于 `/var/lib/xplore-wifi-assistant/mac-experiment.json`，其中包含恢复所需的 MAC、SSID、IP 和连接信息；文件权限受限，不要公开或提交到 GitHub。
- NetworkManager 模式会临时克隆当前连接配置，可能短暂包含该配置中已有的 Wi-Fi 凭据，恢复时会删除临时配置。
- 发布日志或截图前，应脱敏 MAC、SSID、IP、BSSID、账号和网络标识。

**验证边界：** 项目离线测试覆盖接口识别、MAC 格式、模拟后端、恢复流程、Portal 探测解析和日志脱敏。真实无线芯片/驱动是否允许修改 MAC、DHCP 是否恢复、探测点是否可达、目标网络是否允许认证会话继承，仍需在目标树莓派及获准网络中实测。请参阅 [TEST_REPORT.md](https://github.com/Xplore-LAB/portal-mac-experiment/blob/release/v0.4.0/TEST_REPORT.md) 和 [SECURITY.md](https://github.com/Xplore-LAB/portal-mac-experiment/blob/release/v0.4.0/SECURITY.md)。

官方参考：[Raspberry Pi 初始化](https://www.raspberrypi.com/documentation/computers/getting-started.html)、[SSH / VNC 远程访问](https://www.raspberrypi.com/documentation/computers/remote-access.html)、[NetworkManager 文档](https://networkmanager.dev/docs/api/latest/nmcli.html)。
