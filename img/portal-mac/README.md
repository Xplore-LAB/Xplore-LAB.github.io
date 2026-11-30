# Portal 教程配图

用于博客文章《智能音箱等无屏设备如何连接需网页登录的 Wi-Fi？树莓派 MAC 实验》。

| 文件 | 用途 | 制作方式 |
|---|---|---|
| devices.webp | 常见设备与生活场景，文章封面 | 内置 image_gen 原创生成，WebP 用于网页加载 |
| equipment.webp | 树莓派、电脑、网线等准备物品 | 内置 image_gen 原创生成，WebP 用于网页加载 |
| handoff.svg / handoff-en.svg | 无屏设备、树莓派验证、音箱联网验证 | 可编辑 SVG，分别用于中文和英文正文 |

前两幅为概念插图。设备类别是生活化举例，具体型号和真实网络的兼容性仍需实际确认。

## 封面图提示词

```text
Use case: illustration-story. Asset type: wide editorial cover illustration for a Chinese beginner-friendly blog article about screenless smart devices on Wi-Fi networks with a web login. Create one cohesive landscape illustration, about 3:2. Scene: a calm ordinary student dorm or small apartment corner, light warm ivory background, soft daylight, clean contemporary editorial illustration with tactile matte shading, restrained blue-green accents. Show a balanced family of familiar unbranded devices: one compact smart speaker on a desk, a small indoor Wi-Fi camera, a smart plug and a smart bulb nearby, a round robot vacuum on the floor, and a smartphone with a minimal abstract browser login form on its display. All these device categories should be clearly recognizable and receive balanced visual attention. The phone login is only an abstract shape, with no readable credentials or claims of success. Leave uncluttered negative space in the upper central area for the website's own title overlay; keep the objects mostly in the lower two-thirds, with enough margin for a wide header crop. The illustration should feel inviting and useful to nontechnical readers, not like a cybersecurity advertisement. No text, no letters, no labels, no logos, no watermarks, no checkmarks or success badges. This is a conceptual illustration, not evidence of a real tested setup.
```

## 物品图提示词

```text
Use case: illustration-story. Asset type: inline equipment illustration for the same friendly technology blog. Create a clean landscape 3:2 editorial illustration on a warm ivory desktop, with matte tactile textures, soft daylight, and muted blue-green accents. A tidy overhead three-quarter view of the actual objects someone prepares for a Raspberry Pi Wi-Fi compatibility experiment: a recognizable generic green single-board computer with Ethernet and USB ports, its USB-C power adapter, a microSD card, a laptop displaying a minimal blank terminal window, one coiled Ethernet cable lying between the laptop and board, a smartphone, and a small generic screenless smart device. Keep the items clearly separate and easy to identify with ample whitespace; this is an equipment checklist, so do not invent a wired topology or draw network arrows. Do not include a desktop monitor or keyboard as additional compulsory purchases. No people, no brand markings, no legible terminal commands, no text, no numbers, no labels, no watermarks, no authentication success claims. Style should be an approachable editorial illustration rather than a photorealistic claim of a tested installation.
```

生成方式：内置 image_gen 工具；未使用 CLI/API 备用生成路径。
