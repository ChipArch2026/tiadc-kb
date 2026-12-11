---
type: thesis-book
tb_id: TB12
status: 全文已分章入库
created: 2026-12-10
updated: 2026-12-10
doc_id: "Systematic_Design_of_Analog_CMOS_Circuits_Using_Pre-Computed_Lookup_Tabl"
doc_kind: "经典专著教材"
primary_track: "gm_ID与模拟手工定量设计"
author: "Paul G. A. Jespers and Boris Murmann"
institution: "Cambridge University Press"
year: "2017"
has_chapters: true
tags: [thesis-book, progressive-disclosure]
---
# TB12 Jespers Murmann 2017 专著 gm过ID查表法与模拟CMOS系统化设计

[[00-从这里开始|← 返回总入口]] · [[博士论文与专著管理.base|打开博论与专著分类看板]]

- **英文原名**：*Systematic Design of Analog CMOS Circuits Using Pre-Computed Lookup Tables*
- **作者与机构/出版方**：Paul G. A. Jespers and Boris Murmann（Cambridge University Press, 2017）
- **所属核心赛道**：`gm_ID与模拟手工定量设计` · **文献类型**：`经典专著教材`
- **MCP 分章检索 `doc_id`**：`Systematic_Design_of_Analog_CMOS_Circuits_Using_Pre-Computed_Lookup_Tabl`

## 一、核心工程与学术价值

本书是gm/ID方法论的开山与权威专著，系统阐述了利用SPICE预计算查找表在纳米CMOS工艺下实现手算与仿真高度一致的系统化模拟电路设计方法论，覆盖基本器件建模、gm/ID sizing、噪声/失真/失配以及OTA/LDO/LNA/电荷放大器等大量经典设计实例。

## 二、重点必读章节与跳读指南（省时间 / 省 Token）

- **第2章 (Basic Transistor Modeling)**：深入剖析电荷片模型(CSM)与基础EKV模型，推导表面势、跨导效率 \(g_m/I_D\) 及本征增益等关键公式。
- **第3章 (Basic Sizing Using the gm/ID Methodology)**：核心方法论章节，详述共源级放大器、差分对在固定 \(g_m/I_D\)、\(f_T\) 或电流密度下的手算选型与折中。
- **第4章 (Electronic Noise, Distortion and Mismatch)**：涵盖热噪声、闪烁噪声、非线性失真（HD2/HD3）及随机失配建模与选型折中。
- **第5章 & 第6章 (Practical Circuit Examples I & II)**：提供40多个详尽的实战设计例题，包括偏置电路、共源共栅电流镜、LDO、LNA、电荷放大器及各种OTA（如折叠共源共栅OTA）。
- **第0章与附录**：前言、目录及符号表可略过。

## 三、什么情况下应该按章调取本书？

当需要使用 \(g_m/I_D\) 方法论进行纳米CMOS晶体管手算建模、跨导效率折中、版图级失配估算，或查询OTA、LDO、LNA等复杂模拟模块的系统化设计步骤与Matlab查表代码框架时，推荐调用 `read_paper_section` 查阅本书。
