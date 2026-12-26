# Frame Atlas Skill · 32 种画风，随你挑！

说一句你想画的场景，`$frame-atlas` 帮你挑画风，写出能单独复制的中文提示词。想对比两种画法时，可以固定主体、动作和机位，只换材质与色彩。

**[下载 Skill 安装包（ZIP）](https://github.com/jumpersun/frame-atlas-skill/releases/latest/download/frame-atlas-skill.zip)**　·　[查看 32 种画风](skills/frame-atlas/references/styles.tsv)　·　[阅读 Skill 指令](skills/frame-atlas/SKILL.md)

| 201 · 孔版撞色 | 111 · 剪纸拼贴 |
| :---: | :---: |
| ![暖色天空下，群青鲸背前的浪花散成彩色墨点](docs/201-risograph.jpg) | ![月光下，同一头鲸跃过湖蓝和藏青的层层纸浪](docs/111-papercut.jpg) |
| 浪花散成疏密不一的油墨颗粒 | 浪尖露出纸张的毛边 |

这两张鲸跃图由《请你喝杯 AI》用代码绘制，演示同一构图下的材质变化。Skill 负责选画风、写提示词，生成图片时请把提示词粘贴到你常用的生图工具里。

## 在 Codex 里试试

**直接安装**　下载上面的 ZIP，解压后把整个 `frame-atlas` 文件夹放进项目的 `.agents/skills/` 目录。检查文件路径为 `.agents/skills/frame-atlas/SKILL.md`。

**用命令安装**　如果已安装 Node.js，在项目目录运行下面的命令即可。两种安装方式任选一种。

```sh
npx skills add jumpersun/frame-atlas-skill --skill frame-atlas -a codex
```

在该项目新开一个 Codex 会话，试试片中这句。

```text
$frame-atlas 画一头跃出海面的鲸，给我两种画风。
```

想指定上面两种画风，也可以直接用编号。

```text
$frame-atlas 一头鲸向右跃出海面，胸鳍展开，侧面全景。请按 201 孔版撞色和 111 剪纸拼贴各写一版提示词，保持动作和机位一致。
```

## 先复制两版提示词

**201 · 孔版撞色**

```text
一头鲸向右跃出海面，胸鳍展开，侧面全景。群青鲸背，橙红太阳，三色叠印。浪花散成疏密不一的油墨颗粒。
```

**111 · 剪纸拼贴**

```text
一头鲸向右跃出海面，胸鳍展开，侧面全景。月光下，湖蓝与藏青纸片层层叠起。浪尖露出纸张的毛边。
```

换个题材试试。比如画一只趴在雨天窗台上的橘猫，指定 `102 织物布偶` 和 `103 黏土定格`，看耳尖的绒毛和爪印怎么写。

## 用 Python 离线查画风

在解压后的 `frame-atlas` 文件夹里运行。克隆仓库的用户先进入 `skills/frame-atlas`。脚本只使用 Python 3 标准库，按编号、名称或简称把画面特征拼进场景，适合快速起草。

```sh
python3 scripts/prompt.py --list
python3 scripts/prompt.py "一头鲸向右跃出海面，胸鳍展开，侧面全景" 201 111
python3 scripts/prompt.py "一只橘猫趴在雨天的窗台上" 织物布偶 黏土定格
```

## 关于画风志

[Hailey 的《画风志》](https://lhlgithub.github.io/frame-atlas/) 提供了画风分类、编号与名称。想浏览原图和原作者的创作提示词，可以打开 [201 孔版撞色](https://lhlgithub.github.io/frame-atlas/#style-201)、[111 剪纸拼贴](https://lhlgithub.github.io/frame-atlas/#style-111) 或 [图鉴源码](https://github.com/lhlGitHub/frame-atlas)。

《请你喝杯 AI》独立编写了这份非官方 Skill、选题建议、风格词和离线脚本。仓库和安装包均未收录原图鉴的图片与提示词集。
