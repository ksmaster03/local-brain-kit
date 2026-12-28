# 基层中国的运行逻辑 · 一页总索引

> 可执行 AI Skill · 安装 ID：`nie-grassroots-logic`  
> 14 个 reference 一张图看完：先定位场景，再点开文件。  
> 入口：`SKILL.md`｜原著请购买：聂辉华《基层中国的运行逻辑》

---

## 总览图（三层 + 应用）

```text
                    ┌─────────────────────────────────────┐
                    │  SKILL.md 入口 · 触发词 · 决策树      │
                    └──────────────────┬──────────────────┘
                                       │
          ┌────────────────────────────┼────────────────────────────┐
          ▼                            ▼                            ▼
   ┌──────────────┐            ┌──────────────┐            ┌──────────────┐
   │ I 国家制度    │            │ II 权力运行   │            │ III 基层治理  │
   │ dual-        │            │ power-and-   │            │ local-       │
   │ equilibrium  │            │ positions    │            │ governance   │
   │ tiaokuai-    │            │ village-fit  │            │ development- │
   │ and-rank     │            │              │            │ dilemmas     │
   └──────┬───────┘            └──────┬───────┘            └──────┬───────┘
          │                           │                           │
          └───────────────────────────┼───────────────────────────┘
                                      ▼
                    ┌─────────────────────────────────────┐
                    │ 个人抉择 life-decisions              │
                    │ 求学 · 考公 · 投资 · 养老 · 创业       │
                    └──────────────────┬──────────────────┘
         ┌────────────┬───────────────┼───────────────┬────────────┐
         ▼            ▼               ▼               ▼            ▼
   rezoning-    village-fit    business-      bottom-up-    mega-project-
   household    (村支书等)     environment    project       contest
                              + innovation-
                                risk-boundary
                                      │
                    ┌─────────────────┴─────────────────┐
                    │ playbooks（A–L 快路径）            │
                    │ anti-patterns-voice（反模式+声纹）  │
                    └───────────────────────────────────┘
```

---

## 14 文件 · 一句话 + 何时打开

| # | 文件 | 一句话 | 典型触发 |
|---|------|--------|----------|
| 1 | `dual-equilibrium.md` | 内外冲突双均衡 + 上下同治 + 五命题 | 集权分权、制度韧性、数字时代考核转向 |
| 2 | `tiaokuai-and-rank.md` | 条块结合 + 城市/官员等级 + 晋升 | 属地责任、含权级别、资源跟权力走 |
| 3 | `power-and-positions.md` | 县委书记权界、常务副职、含权量、街道 | 谁管谁、同级谁更有权、选岗 |
| 4 | `village-fit.md` | 村支书适合度、一肩挑、大学生村官 | 谁适合当村支书、村官去不去 |
| 5 | `local-governance.md` | 三座大山、乡镇难题、考核、数字形式主义 | 主官压力、一票否决、迎检 |
| 6 | `development-dilemmas.md` | 招商四象限、土地财政、债、城市化 | 招商、卖地、地方债、大城小城 |
| 7 | `life-decisions.md` | 求学/考公/投资/养老/创业总开关 | 人生选择题总入口 |
| 8 | `rezoning-household.md` | 撤县设区/县改市 · 家庭一页纸 | 设区对房价学区生活的影响 |
| 9 | `bottom-up-project.md` | 昆山三板斧 + 西气东输九步 | 怎么推项目/改革、专家角色 |
| 10 | `business-environment.md` | 亲清指数 + 区域比较检查表 | 选城、投资不过山海关 |
| 11 | `innovation-risk-boundary.md` | 容错创新红黄绿边界 | 敢不敢干、躺平/乱作为 |
| 12 | `mega-project-contest.md` | 抢高铁/枢纽五幕剧本 | 设站争夺、空站虹吸 |
| 13 | `playbooks.md` | A–L 场景快路径 | 已知场景直接照做 |
| 14 | `anti-patterns-voice.md` | 反模式 + 聂氏声音 | 防 AI 空话、伪问题 |

---

## 场景 → 文件（最少打开数）

| 你的问题 | 先读 | 再读 |
|----------|------|------|
| 解释一条地方新闻 | `local-governance` 或 `development-dilemmas` | `playbooks` B |
| 考公/选岗 | `life-decisions` §2 | `power-and-positions` |
| 创业对接政府 | `life-decisions` §5 | `business-environment` + `bottom-up-project` |
| 买房/区域投资 | `life-decisions` §3 | `business-environment` + `development-dilemmas` |
| 高考选城/求学 | `life-decisions` §1 | `tiaokuai-and-rank` |
| 养老落脚 | `life-decisions` §4 | `tiaokuai-and-rank` |
| 撤县设区 | `rezoning-household` | `tiaokuai-and-rank` |
| 村支书/村官 | `village-fit` | `power-and-positions` |
| 推试点/改革 | `bottom-up-project` | `innovation-risk-boundary` |
| 抢高铁站 | `mega-project-contest` | `bottom-up-project` |
| 两城营商比较 | `business-environment` | `life-decisions` |
| 为何不作为/乱作为 | `innovation-risk-boundary` | `local-governance` |
| 宏观央地/集权分权 | `dual-equilibrium` | `tiaokuai-and-rank` |

---

## 关系简图（Mermaid）

```mermaid
flowchart TB
  SKILL[SKILL.md 入口]

  subgraph L1[I 国家制度]
    DE[dual-equilibrium]
    TR[tiaokuai-and-rank]
  end

  subgraph L2[II 权力运行]
    PP[power-and-positions]
    VF[village-fit]
  end

  subgraph L3[III 基层治理]
    LG[local-governance]
    DD[development-dilemmas]
  end

  subgraph APP[个人与应用]
    LD[life-decisions]
    RH[rezoning-household]
    BE[business-environment]
    BU[bottom-up-project]
    IR[innovation-risk-boundary]
    MP[mega-project-contest]
  end

  subgraph META[调用工艺]
    PB[playbooks]
    AP[anti-patterns-voice]
  end

  SKILL --> L1
  SKILL --> L2
  SKILL --> L3
  L1 --> LD
  L2 --> LD
  L3 --> LD
  LD --> RH
  LD --> VF
  LD --> BE
  LD --> BU
  BU --> IR
  BU --> MP
  BE --> DD
  SKILL --> PB
  SKILL --> AP
  PB --> APP
```

---

## 建议阅读顺序（新人）

1. `SKILL.md`（15 分钟）  
2. `dual-equilibrium` + `tiaokuai-and-rank`（骨架）  
3. `power-and-positions` + `local-governance`（县乡体感）  
4. 按你的目标只钻 1 个应用包：`life-decisions` 或 `bottom-up-project` 或 `business-environment`  
5. 输出前扫一眼 `anti-patterns-voice`  

---

*索引随 reference 增减维护；当前 14 个，加厚 v4。*
