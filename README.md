# image-to-live2d-motion-extension

面向已有 Live2D 模型的动作诊断与精修 Skill，主要处理肩肘腕联动、宽袖变形、手型切换和道具接触。以目标播放器为约束，通过同机位对照帧区分关节轨迹、素材配准和绘制层序问题，并给出相应的修复与复测步骤。

> **免责声明**：本项目由 AI 在作者指导下完成，方法源于单个角色的 Web 实践，尚未验证其在不同模型、画风及运行环境中的普适性。内容仅供参考与娱乐，不构成效果或兼容性保证。

## 适用范围

同样是抬手时袖口露缝，成因可能不同。若腕点连续、手掌只在更换手型的一帧偏移，应先检查两张手图的腕根锚点；若掌根位置稳定、袖缘却从手腕后方翻到前方，则应检查遮挡关系。两种情况都不宜先修改整段关节曲线。

| 任务 | 建议提供 | 评审重点 |
|---|---|---|
| 定位已有动作的异常 | 基线预览、问题时间点、相邻帧 | 首次出现偏差的位置及触发条件 |
| 保留原生播放器兼容性 | 目标播放器、模型参数范围、动作文件；涉及网格修改时需可编辑工程 | 现有绑定能否覆盖目标姿态，是否需要补图或调整变形器 |
| 扩展自定义 Web 查看器 | 宿主源码、绘制顺序、视图变换及可修改范围 | Canvas 与模型的坐标对齐、局部遮挡、临时形变恢复 |

本 Skill 提供诊断流程与采样检查工具，不生成模型，也不包含角色素材、查看器或 SDK。Web 叠层依赖宿主的绘制循环，单独导出模型不会保留这部分效果。

## 安装

将仓库克隆到助手配置的技能目录，保留 `SKILL.md` 与各子目录的相对位置。以下 PowerShell 示例假定助手从 `$HOME/.skill` 加载技能；实际路径以客户端配置为准。

~~~powershell
git clone https://github.com/zd935952-bit/image-to-live2d-motion-extension.git "$HOME/.skill/image-to-live2d-motion-extension"
~~~

重新加载技能列表，确认助手可识别 `image-to-live2d-motion-extension`。仅做动作评审时，可直接从 [SKILL.md](SKILL.md) 查阅相关专题，无需安装 Python 或 Cubism SDK。实际修改与渲染需另备相应的工程和运行环境。

## 使用示例

**袖口露缝 · 保留原生绑定**　提供模型副本、动作文件和问题帧。

> 用 $image-to-live2d-motion-extension 检查挥手动作。右臂抬起至 1.2 秒时掌根露空。对比 1.1、1.2 和 1.3 秒的肘点、腕根与袖缘，定位偏差最先出现的位置。修复方案需保留原参数 ID，并能在原播放器中复现。

**道具取放 · 自定义 Web 宿主**　提供查看器源码和可逐帧定位的预览。

> 用 $image-to-live2d-motion-extension 检查角色从口袋取出手机的动作。分别标记手型切换帧和袋口实际遮住掌心的帧区间，检查取出与放回两个方向。若切换发生在可见区，给出调整时序或腕部轨迹的依据。

## 技术文档

[分步诊断实验](references/lab.md)提供袖口截面测量、腕点可达性、手图双锚配准与异常回滚检查。两个几何实验使用合成坐标，不读取模型。

| 专题 | 内容 |
|---|---|
| [直臂宽袖：R05](references/straight-sleeve.md) | 斜截面接触、布面释放、腕部滑移、腋下暗带 |
| [肩肘腕与宽袖](references/arms.md) | 关节隔离测试、落肩缝定位、近脸腕部轨迹 |
| [接触与手型切换](references/contact.md) | 道具取放、托腮支撑、指尖与发束的接触时序 |
| [Web 绘制与参数混合](references/web.md) | 待机与动作优先级、跨画布对齐、顶点恢复 |
| [验收与复测](references/validation.md) | 采样格式、复位误差、画面对照与宿主检查 |
| [案例：佳代子 FINAL 1.0](references/case.md) | 原生绑定与 Web 扩展的分工、取放时序及验证范围 |

## 诊断工具

在仓库根目录运行，需 Python 3.9 或更高版本，仅使用标准库。

~~~sh
python scripts/diagnose.py reach --elbow 2 3 --target 8 11 --limit 5
python scripts/diagnose.py register --root 1 1 --knuckle 3 1 --tip 4 2 --wrist 7 8 --joint 7 12 --contact 5 15
python scripts/check_motion.py examples/transfer.csv
python -m unittest discover -s tests
~~~

前两条命令分别计算简化二维投影下的最近腕点和双锚配准后的指尖偏差。上例的腕点为 (5, 7)，距目标 5 个单位；配准后的指尖为 (5, 14)，距接触点 1 个单位。两项计算互相独立，不替代模型关节限位与画面检查。

取放动作的[示例数据](examples/transfer.csv)为合成样本。检查器要求动作从空手开始，经历一次取物和一次放回，且两次切换前后的采样点均标记为已遮挡。腕点终止位置与起始位置的距离不得超过指定容差。遮挡标记由输入提供，检查器不分析图像；画面是否穿插仍需逐帧确认。

## 致谢与许可

感谢 **mvrks-inc 团队及贡献者**开发的 [image-to-live2d](https://github.com/mvrks-inc/image-to-live2d)。案例的基础模型通过该工具制作。上游已提供手臂拆件、关节绑定和指尖目标求解，本项目侧重已有模型的动作诊断与可选 Web 扩展。

特别感谢 **[Kang0518](https://github.com/Kang0518)** 分享的 [image-to-live2d-workflow](https://github.com/Kang0518/image-to-live2d-workflow)。该工作流涵盖角色结构分析、拆件与补图决策及制作验收，可与本项目的动作专项检查配合使用。

本项目为独立的非官方扩展。原创 Skill 指令、文档、示例和检查工具采用 [Apache License 2.0](LICENSE)。上文的用途说明不附加许可限制。两个关联项目分别适用其 [Apache-2.0](https://github.com/mvrks-inc/image-to-live2d/blob/main/LICENSE) 与 [GPL-3.0-only](https://github.com/Kang0518/image-to-live2d-workflow/blob/main/LICENSE) 许可。本仓库不分发上述项目的实现，亦不授予角色、原画、模型或 SDK 的使用权。
