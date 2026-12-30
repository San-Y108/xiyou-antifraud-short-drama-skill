# 西游反诈竖屏短剧 Skill v3.3.0

从真实案例和西游原著出发，制作国风三维反诈动画。可直接[阅读技能](skills/xiyou-antifraud-short-drama/SKILL.md)，也可打开[完整协作项目与角色库](https://github.com/San-Y108/xiyou-antifraud-studio)。

## 从选题到交付

**先审逐秒分镜，再做画面。** 新拍或重排先按正戏时间列明每秒的说话人、原句片段、听者、动作和观众能看见的证据，静默时写清发生什么。按试读安排时间，逐秒记录不要求逐秒切镜。确认故事后仍须先审分镜，之后才准备重要帧、人物图与试听。三项明确确认后按本批授权生成，已确认未变的部分不重复询问。

**即梦拍正戏，Codex 做必要剪接。** 人物表情、口型、动作、道具、屏幕文字和遮挡都由即梦在同一段里拍清楚。人物图、重要帧和界面样张只作拍摄参考。Codex 选合格原段、裁首尾、按已审顺序衔接，负责定声、混音、单行对白字幕、片头片尾、导出和验收。未经用户明确指定，不往正戏贴图、加解释浮窗、改脸补嘴、换背景道具或拼接动作。画面有误先换同镜合格原段，仍缺再按授权由即梦补拍该段。

**生成任何视频前，先让用户看重要帧和人物形象，试听每位角色的声音。** 用[一份 Markdown](skills/xiyou-antifraud-short-drama/assets/templates/开拍前确认.md)展示本批实图和样音，包括复用项。三项明确确认后才能试拍、批量生成或补拍，免费试生成同样适用。同批确认过的材料未变时无需重问，变更只核对受影响项。

- Codex 统筹选题、调研、故事结构、审查、制片、技术提示词、送审、素材归档、必要剪接与验收。Jcode 只负责分镜和视频内容语言，包括对白、旁白、画面文字与片头片尾文案。已有定稿直接沿用，只合并委托缺项或需修改的镜号。Jcode 只用 Gemini 4 Neon。思考上限为 High（高深度推理），禁用极限深度（xhigh），返修与重试也适用。此限制不改变 Codex 的模型选择。
- 出图后立即[保存每版造型和独立样音](skills/xiyou-antifraud-short-drama/references/production-and-budget.md#逐人留档)。先显示重要帧，再逐人展示本人图及试听。全系列沿用已定形象和声线。
- 时长和预算按当批要求，授权与发布分开核实。
- 交付前按[声画复验](skills/xiyou-antifraud-short-drama/references/series-continuity.md)连听同角、逐句看嘴、核对字幕换条。手机亮屏显示可读内容，机背不透字，不用马赛克或糊块遮错。

## 安装

在支持 Agent Skills 的环境中运行以下命令，并选择 `xiyou-antifraud-short-drama` 与实际宿主。

```bash
npx skills add San-Y108/xiyou-antifraud-short-drama-skill
```

也可下载本仓库 main 分支，将 `skills/xiyou-antifraud-short-drama/` 放入当前宿主技能目录并刷新。必需依赖 `short-drama-write`、`short-drama-storyboard` 与 `short-drama-review` 来自 MIT 协议的 `zenstory-ai/drama-skills`，进入安装后的技能目录运行以下命令检查并补齐缺项，不覆盖已有技能，指定其他宿主目录可加 `--dest` 参数。

```bash
python3 scripts/ensure_dependencies.py --check
python3 scripts/ensure_dependencies.py --install
```

## 使用与校验

在对话中调用 `$xiyou-antifraud-short-drama` 并给出诈骗类型与授权范围即可启动，详见 [快速开始示例](examples/start-here.md) 与 [制作要求](docs/requirements.md)。

```text
使用 $xiyou-antifraud-short-drama，基于冒充客服退款案例制作国风三维动画短剧，先完成案例核验、剧本与分镜，再提交开拍前确认单。
```

## 本地检查

安装包提供说明、模板和脚本。图音素材、平台账号和模型由使用方准备。依赖安装器支持 Python 3.9 及以上。可选的[送审核对工具](skills/xiyou-antifraud-short-drama/references/production-and-budget.md#核对送审材料)需要 Python 3.11 以上和 FFmpeg。成片技术检查还需要 ffprobe。

在仓库根目录运行以下命令。将文件名换为本次实际文件，`--snapshot` 只创建待确认记录。收到用户回复并由制片端据实登记后，再运行 `--record`。脚本不提交任务，也无法代替用户确认。

```bash
python3 -m unittest discover -s tests -v
SKILL=skills/xiyou-antifraud-short-drama
python3 "$SKILL/scripts/check_preflight.py" 开拍前确认.md --snapshot 本批送审记录.json
python3 "$SKILL/scripts/check_preflight.py" 开拍前确认.md --record 本批送审记录.json
python3 "$SKILL/scripts/verify_video.py" 成片.mp4 --srt 成片.srt --output 验收.json
```

## 许可证

原创工作流、模板与脚本采用 [MIT](LICENSE) 许可证。外部依赖保留[各自的许可证](THIRD_PARTY_NOTICES.md)。
