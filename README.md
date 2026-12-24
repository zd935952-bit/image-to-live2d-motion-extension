# image-to-live2d-motion-extension

> **免责声明**｜本项目由 AI 在作者指导下完成。方法来自单个角色的 Web 实验，**尚未证实对其他模型、画风或宿主的普适性**。仅供学习、参考与娱乐，不保证自动适配或达到生产质量。请在副本上验证，尊重原作者与素材权利。用途说明不增加许可证限制。

一个给 AI 助手使用的 Live2D 动作精修 Skill。它帮助你判断：什么时候继续调原生关节，什么时候需要重画袖口，什么时候问题其实出在遮挡时机。

**只分享方法，不分发模型。** 不含角色图片、运行包、SDK、查看器或角色专用脚本。不是一键建模器，也不是上游官方插件。

## 致谢

- 感谢 **mvrks-inc 团队与贡献者**的 [image-to-live2d](https://github.com/mvrks-inc/image-to-live2d/tree/main)。原案例使用它完成基础建模。手臂拆件、原生关节和指尖目标求解已有上游支持。
- 特别感谢朋友 **[Kang0518](https://github.com/Kang0518)** 及其分享的 [image-to-live2d-workflow](https://github.com/Kang0518/image-to-live2d-workflow)。如果你还在判断角色结构、拆件和验收范围，推荐先看这套工作流。

本项目关注更窄的一段：从已有模型到一段能看清接触、遮挡与回落的动作。由 [zd935952-bit](https://github.com/zd935952-bit) 整理分享，非上述项目的官方版本。

## 使用

把整个仓库放到支持 `SKILL.md` 的助手的技能目录，文件夹名保持 `image-to-live2d-motion-extension`，刷新技能列表。不同助手的安装路径不同。也可直接把[技能入口](SKILL.md)和 references 目录交给能读文件的助手。不要覆盖原有 skill。

例如，给助手一份可用的模型副本或现有 Web 工程，再这样提问：

~~~text
使用 image-to-live2d-motion-extension。抬手时袖口会从手腕上滑走。
先比较静止、屈肘和回落三帧，分清是腕根错位还是袖缘层序问题。
目标是保留原生播放器兼容性；先给最小修改，再用相同机位复测。
~~~

~~~text
我可以修改网页绘制循环。请检查拿手机时道具为什么会突然出现。
列出腕点、袋口遮挡和手型切换的时间关系，不要直接照搬案例秒数。
~~~

| 遇到的问题 | 从这里开始 |
|---|---|
| 想抬手到脸旁，但不想丢掉原生兼容性 | [手臂、宽袖与腕路](references/arms.md) |
| 手机闪现、手穿过口袋、托腮重影 | [接触和换手型](references/contact.md) |
| 跟随抢动作、发束越飘越远 | [Web 合成与待机](references/web.md) |
| 想知道怎样算修好 | [验收与采样工具](references/validation.md) |
| 想看实际项目的取舍 | [佳代子 FINAL 1.0 方法复盘](references/case.md) |

## 不装模型也能试

在仓库根目录用 Python 3.9+ 运行以下命令，无第三方包。示例是手写的合成数据，不是模型导出。

~~~sh
python scripts/check_motion.py examples/transfer.csv
python -m unittest discover -s tests
~~~

第一条检查腕点是否回位以及换道具时的遮挡标记，第二条运行正反例。工具只读本地 CSV，不连接模型或网络。数值通过不代表画面无穿插。

## 许可

本站原创技能指令、文档、示例和检查工具按 [Apache-2.0](LICENSE) 分享。上游 [image-to-live2d 的许可](https://github.com/mvrks-inc/image-to-live2d/blob/main/LICENSE) 与朋友的 [工作流许可](https://github.com/Kang0518/image-to-live2d-workflow/blob/main/LICENSE) 分别适用于其自身。本仓库只链接这两个项目，不打包其实现，也不授予角色、原画、模型或 Live2D SDK 的权利。
