# CHANGELOG

本專案的版本紀錄。格式參考 [Keep a Changelog](https://keepachangelog.com/zh-TW/1.1.0/)。

## [Unreleased]

### 變更

- **補齊公平判斷準則：觀察到 ≠ 現在還在發生。** 解決評估窗口前期已淘汰的舊行為被當成現況誤報的問題。列為「目前沒做好／不足」之前，必須確認該行為在評估窗口後半期仍有出現；只在前段出現且後續已改進或被新工具取代的，轉列為「期間內已改進的做法」（正面演進證據），不得列為現況不足。感謝 [dindins](https://github.com/dindins) 的 #4。
- **LV4 引入實踐者與架構者分階，並明確 Golden Dataset 晉級條件。** 將模組化能力細分為「LV4 模組實踐者」（SOP/Skill 被多次複用）與「LV4+ 系統架構者」（隨附 Golden Dataset / Test Cases 邊界測試案例）。若未附測試案例，評為實踐者並提供友善晉級指引。
- **LV5 擴充例外處理與系統韌性（Failover / Fallback）。** 明確將「模型額度耗盡/故障時自動切換備援入口（如 GPT 換 Antigravity/開源模型）」、「指數退避重試（Exponential Backoff）」與「預算/呼叫上限防呆」納入系統級營運的有效證據。

### 修正

- **2026-12 紀錄格式變動造成計數錯誤。** ① 新版 `codex exec` 的 `thread_source` 也是 `user`，被算成本人操作，現在 exec／sdk 先判為 automation；② Claude Code 子代理對話改存在 `subagents/` 目錄底下，`collect.py` 只掃第一層會讓子代理變成 0，現在遞迴掃描並一律標 subagent；③ Antigravity 工具改名（`read_file`、`write_file`、`edit_file`、`invoke_subagent` 等），新舊名都認，`step_type` 132 與 15 重複不重算。`references/log-sources.md` 同步更新。感謝 [icestone0128](https://github.com/icestone0128) 的 #6。
- **Claude Code 的續接摘要與 Skill prompt 被算成本人發言。** context 用盡後注入的 `This session is being continued from a previous conversation…`、Skill 載入時帶進來的 prompt 本體、排程喚醒與圖片說明，都以 user 身分寫進 transcript，會混進 `cases.md` 的「修正時說了什麼」與 `correction_turns`。`collect.py` 現在略過帶 `isCompactSummary`／`isMeta` 旗標的 user turn，舊版沒有旗標時以開頭字串備援。對話則數不變，本人發言數與修正訊號會下降。感謝 [dindins](https://github.com/dindins) 的 #4。
- **報告骨架的總覽三欄變成直排。** `report-skeleton.html` 用了 `.lede`、`.glance`、`.do`、`.bento-axes .k` 卻沒定義樣式；從 `docs/assets/report.css` 同步回來（含 800px 以下改直排與列印不斷頁），並註明量表的 `class="on"` 要移到實際等級。同樣來自 #4。

## [0.4.6] - 2026-09-09

### 修正

- **Windows 非 UTF-8 locale 會弄壞證據檔。** `collect.py` 讀寫 transcript、annotation、`summary.json`、`metrics.md`、`cases.md` 時改為明確指定 `encoding=utf-8`。感謝 [ian0953329333](https://github.com/ian0953329333) 的 #2／#3。
- **Claude Code Monitor 的看門事件被算進本人發言。** `NOISE_PREFIX` 補上 `<task-notification` 與 `[SYSTEM NOTIFICATION - NOT USER INPUT]`。對話則數不變，本人發言數會下降。感謝 [iweace0718](https://github.com/iweace0718) 的 #1。

## [0.4.5] - 2026-09-08

### 修正

- **報告漏人物志、重跑卻變成 Demo。** 貼上模式先前會去抓 README，模型跟著打開虛構示範 HTML，把林可安／周子寧／何柏廷抄成「你的報告」；骨架裡的人物志又只有一行代號，四軸格容易被省掉。現在：版型只准用 `report-skeleton.html`、明文禁止抓 Demo；總覽沒有代號＋四軸 2×2 不算交卷；重跑必須用同一批證據補區塊。

## [0.4.4] - 2026-09-08

### 修正

- **原版三塊重新釘進報告**：工作系統／組織強度對照、AI 對事業背景的掌握、應用成熟度（一次性用法 → 制度化流程）。規格目錄本來就有位置，但真報告常被寫成「系統長什麼樣子／值得留下」，只用多棲圖和「已經在用」帶過。判準寫回 [`evidence-rules.md`](references/evidence-rules.md)；第 4 節順序改為對照表 → AI 掌握 → 多棲／齒輪 → 系統驗證；第 5 節必須寫成熟度全名。評測新增 E1–E3。

### 新增

- **[`ROADMAP.md`](ROADMAP.md)**：公開後續開發清單（呈現、來源覆蓋、判準公平、團隊導入），讓外人知道還沒做什麼、該開 Issue 還是直接 PR。

### 文件

- **致謝＆製作**：由 [有序設計陳敬儒](https://www.inorder.studio/) 起草，[雷蒙](https://raymondhouch.com/) 擴寫開源；連到原版 [檢核 Prompt](https://inorders.notion.site/ai-prompt)。

## [0.4.3] - 2026-09-08

### 調整

- **入口頁**：三張 Demo 卡改成可浮起的獨立按鈕，加上指路 chevron 與「看這份示範報告」；補上與報告頁同一套浮動 TOC；標題列改連 GitHub，作者只留在文末並加上出處連結。
- **README**：拿掉本機 `http.server`，改指公開 Demo；新增英文 [`README.en.md`](README.en.md)。使用方式提前、分 Agent／網頁版兩條路；流程細節移到 [`docs/how-it-works.md`](docs/how-it-works.md)。
- **貼上模式 Prompt**：帶公開 repo 網址；禁止停在「請再貼紀錄／我沒有記憶」。有這一串就寫，沒有仍交 HTML。

## [0.4.2] - 2026-09-08

### 新增

- **公開入口頁** `docs/index.html`：給「AI 幾級了」被搜到與被引用用。三份 Demo 各有獨立標題與 canonical。品牌網址規劃為 `https://ai.lifehacker.tw/reports/ai-level-check-demo/`。

## [0.4.1] - 2026-09-08

### 新增

- **公開示範站 `docs/`**：三份虛構報告（LV1／LV3／LV4），目錄可切 Demo 1／2／3。不是真實使用者紀錄。本機 `python3 -m http.server 8767 --directory docs`；公開網址等 GitHub Pages（來源 `/docs`）或後續掛到 `ai.lifehacker.tw/reports/`。

## [0.4.0] - 2026-09-08

### 新增

- **Antigravity（agy）來源**：本機有 `~/.gemini/antigravity/` 就一起掃，沒有就略過，仍以 Claude Code ＋ Codex 為主。桌面與 CLI 算同一個入口。對話在 sqlite ＋ protobuf 裡，step_type 14 是本人發言。
- **工作量欄位 `effort`**：本人對話則數、打出去的訊息數、平均每則對話幾則訊息。Token 只列 Claude／Codex 的**模型輸出**（輸入含大量重複 context，加總會膨脹；Antigravity 本機庫掃不到用量）。報告上必須附這句備註，不得換成能力分數：

  > 最好的 AI 工作者是用最少的訊息數跟最少的 token 達到一樣的成果；但因為每個人對工作成果好的標準不同，這個數字無法直接拿來評估，僅供參考。

## [0.3.1] - 2026-09-08

### 修正（LV5 定級）

上一輪把兩件事當成 LV5 硬門檻，會讓已在營運的系統永遠停在 LV4＋：

1. **例外處理 ≠ 窗口內跑過隔離演練。** 人在迴路（只建草稿、本人審閱後發送、規則另開對話回寫）算例外處理。四項系統驗證第 2 項未測，不得把等級封在 LV4。
2. **多棲的必要條件是 A+B**（兩個入口有本人操作＋共用層兩邊讀得到）。一家雲端掛了立刻切（C）窗口內沒發生，寫尚未觀察，不得擋 LV5。

並在 `levels.md`／`SKILL.md`／`automation-gears.md` 寫明：五顆自動化齒輪是 LV4「固化成代理」與 LV5「系統自己在跑」的具體形態，不是獨立一級。

另：報告齒輪與系統檢查格子改為 `minmax(0,1fr)`，避免撐破主欄。給網頁版 Chat 的複製 Prompt 放在 `prompts/chat-paste.md`，README 不再叫人貼整份 `SKILL.md`。

## [0.3.0] - 2026-09-08

### 新增

- LV5 多棲：日常依賴雲端 LLM 時，同一套規則與技能至少兩個獨立入口能接著做。
- `collect.py` 產出 `habitats.human_by_source`。

## [0.2.0] - 2026-09-08

### 新增

- **`references/automation-gears.md` 與 `automation_gears` 偵測**：把「有沒有做自動化」
  拆成五顆具體的齒輪（時間排程／網路鉤子／生命週期鉤子／CI-CD／守護與心跳），
  分類來自雷蒙三十《超級 AI 個體》課程附錄〈驅動 AI 的 5 種永恆齒輪〉。
  五顆都在硬碟上留痕跡，掃現有證據包就查得到，不需要受評者填任何表。
- 齒輪接進 LV4／LV5 的判準：LV4 的「固化成代理」有了具體化的形態，
  LV5 常見形態是兩顆以上咬合。**都不是硬門檻**——
  一份被反覆使用的 SKILL.md 同樣算 LV4，五顆各自為政、沒有錯誤處理也到不了 LV5。

### 設計取捨

- **覆蓋度不是分數，寫死在規則裡。** 五顆全用過不比兩顆好；
  沒有那個需求就不該用那顆齒輪。報告出現覆蓋度的地方一律要附這句，
  也禁止畫成雷達圖或進度條。
- **齒輪回答「有沒有讓它自己跑」，四項系統驗證回答「跑得對不對」。** 兩件事分開判。
- 未觀察到的齒輪只能寫「本期間未觀察到」——齒輪是期間快照，
  三個月前設好一直穩定在跑的東西，這期間根本不會被動到。

### 偵測踩坑（值得記下來）

第一版直接用關鍵字掃所有指令字串，同一批資料 5 顆全中，但證據是
`rg -n -i "…webhook…"`——那是在**搜尋** webhook，不是在**架** webhook；
`cat > x.py <<'EOF'` 的 heredoc 內文更會整段誤中。

收緊成「只認做了、不認提到」（寫檔／狀態改變動詞／專用工具三種訊號，
指令先在第一個 `<<` 切斷）之後變成 3／5，每顆都指得出真實 artifact。
**會誤報的偵測器比沒有偵測器更危險**，因為它產出的是看起來有根據的假證據。

### 文件

- README 移除 T 級那句，全專案統一 LV0–LV5 命名。

## [0.1.1] - 2026-09-07

第一次拿真實資料跑完整流程（14 天、1256 則對話）後修掉的四個 bug。
四個都是只有在真人紀錄上才會現形的問題，合成測試資料抓不到。

### 修正

- **系統注入被當成使用者的第一次交辦**：Codex 會把可安裝的 plugin 清單塞進 user message，
  Claude Code 的 Stop hook 條件也以 user 身分注入。兩者都會變成案例裡的「第一次交辦」，
  讓報告引用到雷蒙根本沒打過的字。已加入 `NOISE_PREFIX` / `NOISE_CONTAINS`。
- **委派行為被誤報成零**：`DELEGATE_TOOLS` 只認 Claude Code 的 `Agent`/`Task`，
  Codex 的 `spawn_agent`/`wait_agent`/`list_agents`/`followup_task` 一個都沒認到，
  結果報告會說「沒有分工」，但紀錄裡明明有 44 次委派呼叫。已補齊 Codex 那組。
- **第一則發言被算成修正**：「這個連結放錯了，你檢查一下」是交辦，不是修正 AI 這一輪的產出。
  `correction_turns` 與案例抽樣都改成只算每則對話第一次交辦之後的發言，兩邊數字才對得起來。
- **從指令挖出來的檔名夾帶 diff 內容**：`apply_patch` 的檔名後面會黏到換行與 diff，
  產出過 `SKILL.md\n@@\n-version:` 這種假路徑。`note_write()` 現在會清乾淨並丟掉不像路徑的東西。

### 已知限制（未修，記錄在案）

- 修正訊號的關鍵詞是否定句（「不對」「錯了」）。有些人的修正方式是逐條重下規格而不是說「錯了」，
  這種會被算成 0 次。數字本身不能拿來定級，必須回去讀案例原文——
  這正是 [levels.md](references/levels.md#對照證據包欄位) 要求的讀法。

## [0.1.0] - 2026-09-07

第一版。從有序設計陳敬儒的「有序 AI 工作力檢核 Prompt（通用版）」出發，
把單次貼上的 prompt 改造成可重複執行、有原始證據、可長期累積的開源 skill。

### 新增

- **`scripts/collect.py`**：掃 `~/.claude/projects/` 與 `~/.codex/sessions/`，
  產出證據包（`summary.json`／`metrics.md`／`cases.md`）。
  純標準庫，不連網、不上傳，預設去識別化。
- **human / automation / subagent 三向分流**：這是原版 prompt 沒有處理、
  但會決定整份報告成敗的一件事。同一個紀錄目錄裡同時躺著本人打的字，
  和本人寫的 bot 自己跑出來的 system prompt。同一批 14 天紀錄實測：不分流時
  對話 1255 則、「使用者發言長度中位數」16536 字、「交辦時給了條件」訊號 1214 次；
  分流後只算 human 是 42 則、120 字、17 次——所有行為訊號都會跟著失真。
  提問行為只算 human；automation 獨立列為 LV4–LV5 的實作證據。
- **`references/levels.md`**：LV0–LV5 量表，加上「證據包欄位 → 能支持什麼／
  明確不能支持什麼」的對照表。
- **`references/evidence-rules.md`**：證據歸屬六類、公平判斷八條、
  四種判定量表、七項核心能力、交付檢查。
- **`references/personas.md`**：16 型 AI 使用人物志（四軸：交辦／查核／沉澱／動手）。
  原版沒有這一層；加進來是為了讓報告有一個可以公開、可以聊的部分，
  同時把「等級」留在只給本人看的地方。
- **`references/privacy.md`**：三條紅線、資料處理、給公司與給個人的兩套用法。
- **`references/log-sources.md`**：Claude Code 與 Codex 紀錄格式的實測文件，
  含欄位分布數字。
- **`references/report-design.md`**：兩層報告結構與單檔 HTML 規範。
- **`scripts/publish.sh`**：推報告進團隊 private repo。
  不 force push、不覆蓋既有期間、不推 evidence、沒有 `--yes` 一定停下來確認、
  推之前掃一次金鑰。
- 安裝說明：Claude Code、Codex、Cursor、團隊部署。

### 與原版 prompt 的主要差異

| | 有序原版 | 本專案 |
| :-- | :-- | :-- |
| 證據來源 | AI 當下讀得到什麼就用什麼 | 掃本機紀錄，產出可核對的證據包 |
| 可重複性 | 每次貼上、結果隨平台浮動 | 同一份證據包可重跑、可比對 |
| 人機分流 | 未處理 | 三向分流，提問行為只算 human |
| 累積 | 單次報告 | 週期執行 ＋ git 存證 |
| 分型 | 無 | 16 型人物志 |
| 隱私 | 靠 prompt 內的規則 | 收集階段就去識別化，加上部署層的制度規範 |

原版已經處理好、本專案原樣保留的部分：證據歸屬、公平判斷、
四種判定量表、系統驗證四項、報告用語規則、禁止排名與百分位。
這些是原版最扎實的地方，沒有改的必要。
