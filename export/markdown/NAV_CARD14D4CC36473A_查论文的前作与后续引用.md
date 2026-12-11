---
card_id: "CARD14D4CC36473A"
layer: "NAV"
card_type: "navigation"
title: "查论文的前作与后续引用"
paper_id: ""
arch_family: ""
signal_domain: ""
venue_group: ""
research_group: ""
calib_mode: ""
primary_category: ""
source: "tiadc-kb 0.9.0-preview.1"
---

# 查论文的前作与后续引用

> [!important] 本索引只表示本批 **143 条核对过的原文书目引用**，涵盖71篇论文。**未出现不等于未引用，也不表示没有后续工作。** A→B 表示 A 在自己的参考文献中引用 B，版本对应与具体技术机制见证据表。

143条已核对引用图 · 高速前端专题图 · 原文PDF+Ref证据

| 论文 | 该文引用的库内论文（前作） | 本批中明确引用该文的后续论文 |
|---|---|---|
| TI003 | TI005 [Ref.3], TI052 [Ref.6], TI092 [Ref.7] | 未在本次样本中定位 |
| TI005 | TI007 [Ref.20], TI035 [Ref.25], TI043 [Ref.10], TI052 [Ref.15], TI093 [Ref.24], TI029 [Ref.38], TI066 [Ref.31], TI078 [Ref.32] | TI003 [Ref.3] |
| TI007 | 未在本次样本中定位 | TI005 [Ref.20] |
| TI009 | TI013 [Ref.7], TI014 [Ref.3], TI015 [Ref.10], TI058 [Ref.6], TI066 [Ref.8], TI031 [Ref.2], TI053 [Ref.9] | 未在本次样本中定位 |
| TI012 | TI043 [Ref.13], TI047 [Ref.16], TI052 [Ref.14] | TI029 [Ref.10], TI011 [Ref.12], TI001 [Ref.10] |
| TI013 | TI059 [Ref.6] | TI009 [Ref.7] |
| TI014 | TI015 [Ref.6], TI046 [Ref.11], TI048 [Ref.24], TI058 [Ref.3], TI059 [Ref.9], TI066 [Ref.7] | TI009 [Ref.3] |
| TI015 | TI050 [Ref.3], TI058 [Ref.1], TI067 [Ref.4] | TI009 [Ref.10], TI004 [Ref.4], TI014 [Ref.6], TI028 [Ref.9], TI031 [Ref.9], TI016 [Ref.7] |
| TI024 | TI043 [Ref.2] | TI001 [Ref.14] |
| TI029 | TI012 [Ref.10], TI043 [Ref.7], TI052 [Ref.9] | TI005 [Ref.38], TI001 [Ref.29] |
| TI035 | TI058 [Ref.9], TI059 [Ref.8], TI066 [Ref.7], TI089 [Ref.2] | TI005 [Ref.25], TI028 [Ref.11] |
| TI043 | TI052 [Ref.3] | TI005 [Ref.10], TI012 [Ref.13], TI024 [Ref.2], TI029 [Ref.7], TI041 [Ref.3] |
| TI047 | TI052 [Ref.8], TI058 [Ref.10] | TI012 [Ref.16], TI011 [Ref.2], TI001 [Ref.35] |
| TI052 | TI092 [Ref.1] | TI003 [Ref.6], TI005 [Ref.15], TI012 [Ref.14], TI029 [Ref.9], TI043 [Ref.3], TI047 [Ref.8], TI011 [Ref.10], TI045 [Ref.1], TI001 [Ref.9] |
| TI057 | TI066 [Ref.12], TI068 [Ref.4] | 未在本次样本中定位 |
| TI058 | TI059 [Ref.16], TI095 [Ref.2] | TI009 [Ref.6], TI014 [Ref.3], TI015 [Ref.1], TI035 [Ref.9], TI047 [Ref.10] |
| TI066 | TI078 [Ref.1] | TI009 [Ref.8], TI057 [Ref.12], TI068 [Ref.11], TI004 [Ref.1], TI005 [Ref.31], TI011 [Ref.13], TI014 [Ref.7], TI035 [Ref.7], TI039 [Ref.3], TI045 [Ref.18], TI046 [Ref.9], TI053 [Ref.3], TI092 [Ref.4] |
| TI068 | TI066 [Ref.11] | TI011 [Ref.14], TI046 [Ref.8], TI057 [Ref.4] |
| TI092 | TI066 [Ref.4] | TI003 [Ref.7], TI052 [Ref.1], TI023 [Ref.14] |
| TI093 | TI095 [Ref.1], TI067 [Ref.2] | TI005 [Ref.24], TI002 [Ref.6], TI006 [Ref.23], TI031 [Ref.19], TI089 [Ref.2], TI091 [Ref.1] |

## 带原文正文语境的引用（比仅看References更有用）

> 注意：comparison ≠ invention inheritance。以下是已读 **正文引用上下文** 后的谨慎解释，尚未据此声称晶体管连接完全继承。

| 论文关系 | 明确比较的机制 / 方法 | 原文正文 PDF 页 |
|---|---|---|
| TI003 → TI005 | 正文将先前独立 Ka-band 首级T/H采样前端作为对照，指出未计入集成unit ADC带来的负载限制；Fig.2(c) 提到单个首级T/H与后级时间窗口。**边界**：原文明确比较，非直接照搬 | p.1 |
| TI003 → TI052 | Fig.2(a) 关联 inline demux，正文指出它降低 skew 却仍受各demux开关带宽失配影响。**边界**：原文明确列举局限 | p.1 |
| TI003 → TI092 | Fig.2(b) 将 master T/H 作为既有方案，正文指出输入衰减随unit ADC电容增长而恶化。**边界**：原文明确列举局限 | p.1 |
| TI043 → TI052 | 正文明确提到90GS/s旧SAR子ADC方案[3]，比较新一代子ADC更高的低频SNDR和可容忍的前端衰减。**边界**：明确对照早期原型；Ref[3]为2014会议版本 | p.3 |
| TI024 → TI043 | 输入开关关断阶段寄生馈通采用输入/输出之间的dummy交叉耦合器件补偿，段落明确附[2]。**边界**：明确引用具体技术方法；未核对是否电路实现完全相同 | p.7 |
| TI047 → TI052 | 时钟skew校准参考[8]–[10]，正文明确比较其PRBS输入与前作[8]使用正弦训练的区别。**边界**：明确对照训练激励，不是说整个算法相同 | p.5 |
| TI005 → TI007 | 用Zhang等[20]在30GHz输入、72GS/s下的SNDR作为高频采样基准，并讨论时偏校准成本。**边界**：性能/校准对照，不是前端开关继承 | p.2 |
| TI029 → TI043 | 讨论NMOS Rank1采样与bootstrapped采样的track window、共模和负载约束，引用[7]–[10]一组前作。**边界**：问题背景引用，未证实直接复用 | p.178 |

| TI002 → TI087 | 引用语境：仅性能对照。引文：“B. Vaz ISSCC'17[9] TI Pipe-SAR 16nm N/A 4 13 N/A 67.0 57.3 513 214.2 153.2 1.04 Yes Foreground Foreground” | p.4 |
| TI002 → TI093 | 引用语境：数字校准/失配。引文：“the offset and gain mismatches among the different channels, caused by the partial interleaving of MDACs and backen…” | p.2 |
| TI004 → TI015 | 引用语境：时钟/时偏。引文：“The first category of calibration techniques extracts timing-skew errors by using an additional reference channel tha…” | p.1 |
| TI004 → TI053 | 引用语境：时钟/时偏。引文：“The first category of calibration techniques extracts timing-skew errors by using an additional reference channel tha…” | p.1 |
| TI004 → TI059 | 引用语境：时钟/时偏。引文：“The first category of calibration techniques extracts timing-skew errors by using an additional reference channel tha…” | p.1 |
| TI004 → TI066 | 引用语境：时钟/时偏。引文：“The first category of calibration techniques extracts timing-skew errors by using an additional reference channel tha…” | p.1 |
| TI005 → TI029 | 引用语境：输入缓冲/接口、时钟/时偏。引文：“Enhancing the BW for a given source impedance and capac- itive load CL is traditionally achieved by a bridged T-coil …” | p.5 |
| TI005 → TI066 | 引用语境：时钟/时偏、背景综述。引文：“Some approaches employ extra hardware such as a reference ADC lane [31] or a globally injected sawtooth-like dither […” | p.3 |
| TI005 → TI078 | 引用语境：时钟/时偏、交织架构/采样组织。引文：“An additional front-end sample switch [32] operating at a smaller duty cycle than the interleaved switches [Fig. 4(b)…” | p.3 |
| TI006 → TI032 | 引用语境：背景综述、数字校准/失配。引文：“analog-to-digital converters (ADCs) to digitize signals with bandwidths exceeding hundreds of MHz at moderate resolut…” | p.1 |
| TI006 → TI037 | 引用语境：参考/CDAC网络、数字校准/失配。引文：“The random spikes of the reference voltage, combined with the parasitic impedance of its distribution network, result…” | p.2 |
| TI006 → TI039 | 引用语境：时钟/时偏、数字校准/失配、参考/CDAC网络。引文：“The random spikes of the reference voltage, combined with the parasitic impedance of its distribution network, result…” | p.2 |
| TI006 → TI087 | 引用语境：背景综述。引文：“wireless standards demand analog-to-digital converters (ADCs) to digitize signals with bandwidths exceeding hundreds …” | p.1 |
| TI006 → TI093 | 引用语境：时钟/时偏、数字校准/失配。引文：“While offset and gain mismatches are easily calibrated in the digital domain, the timing skew calibration is challeng…” | p.2 |
| TI006 → TI095 | 引用语境：时钟/时偏、数字校准/失配。引文：“While offset and gain mismatches are easily calibrated in the digital domain, the timing skew calibration is challeng…” | p.2 |
| TI008 → TI083 | 引用语境：交织架构/采样组织、数字校准/失配。引文：“SAR ADCs are eﬃcient at 8b, but their limited single-channel speed (<1.5GS/s) necessitates a large number of time-int…” | p.21 |
| TI009 → TI031 | 引用语境：时钟/时偏、数字校准/失配。引文：“The detection of the offset and gain mismatches is relatively straightforward [2], [3], and the corresponding errors …” | p.1 |
| TI009 → TI053 | 引用语境：时钟/时偏、数字校准/失配。引文：“the cross correlation scheme [8] requires a stationary autocorrelation function’s maximum value, and the variance-bas…” | p.1 |
| TI010 → TI011 | 引用语境：时间域量化、背景综述。引文：“Time-domain (TD) ADCs offer another possibility with benefits, such as low input capacitance and friendly technology …” | p.300 |
| TI011 → TI012 | 引用语境：交织架构/采样组织、背景综述。引文：“Without a hierarchical interleaving front-end, the time-interleaved SAR ADCs allow a limited bandwidth due to their l…” | p.86 |
| TI011 → TI047 | 引用语境：交织架构/采样组织、背景综述。引文：“Prior arts [2], [4] show that an 8-bit ADC running at 10 GS/s requires 8–16 time-interleaved SAR ADC channels in FinF…” | p.86 |
| TI011 → TI052 | 引用语境：交织架构/采样组织、输入缓冲/接口。引文：“The hierarchical sampler [8]–[12] provides a solution to strengthen the ADC bandwidth as shown in Fig. 1(a), where th…” | p.86 |
| TI011 → TI055 | 引用语境：交织架构/采样组织、输入缓冲/接口。引文：“The hierarchical sampler [8]–[12] provides a solution to strengthen the ADC bandwidth as shown in Fig. 1(a), where th…” | p.86 |
| TI013 → TI059 | 引用语境：时钟/时偏。引文：“Few timing-skew calibration algorithms have been reported for interleaved ADCs to correct timing error in the analog …” | p.1 |
| TI014 → TI015 | 引用语境：时钟/时偏、输入缓冲/接口。引文：“Besides issues related to the calibration algorithms, a critical drawback of any timing-skew calibration scheme that …” | p.2 |
| TI014 → TI046 | 引用语境：时钟/时偏。引文：“With the growing interest in TI architectures, various timing-skew calibration schemes have been reported [3], [6]–[11].” | p.2 |
| TI014 → TI048 | 引用语境：仅性能对照。引文：“The proposed design exhibits a trivial degradation in SNDR performance at the Nyquist-rate input, as a result of the …” | p.9 |
| TI014 → TI058 | 引用语境：时钟/时偏、背景综述。引文：“architectures have drawn a great deal of attention for their power efﬁciency at high speeds [3].” | p.1 |
| TI014 → TI059 | 引用语境：时钟/时偏。引文：“Stepanovic and Nikolic [9] devised a way to calibrate skews on a sample-by-sample basis, rather than relying on the a…” | p.2 |
| TI014 → TI066 | 引用语境：时钟/时偏。引文：“The calibration algorithms proposed in [3], [7], and [8] make a good use of the autocorrelation property to mitigate …” | p.2 |
| TI015 → TI050 | 引用语境：背景综述。引文：“time-interleaving multiple ADC channels running at a lower rate [1]–[13].” | p.1 |
| TI015 → TI058 | 引用语境：时钟/时偏、背景综述。引文：“The works of [1], [10], and [11] present techniques to calibrate the timing skew in background without an additional …” | p.1 |
| TI015 → TI067 | 引用语境：背景综述。引文：“time-interleaving multiple ADC channels running at a lower rate [1]–[13].” | p.1 |
| TI017 → TI022 | 引用语境：背景综述、仅性能对照。引文：“Interleaving (IL) is essential to achieve sampling rates (FS) above 10GS/s [1-6].” | p.275 |
| TI017 → TI084 | 引用语境：背景综述、仅性能对照。引文：“Interleaving (IL) is essential to achieve sampling rates (FS) above 10GS/s [1-6].” | p.275 |
| TI019 → TI008 | 引用语境：流水/残差/噪声整形、仅性能对照。引文：“The post-amplification residue generation [3], [4] accelerates pipeline ADCs by parallelizing quantization and ampl…” | p.216 |
| TI019 → TI089 | 引用语境：交织架构/采样组织、输入缓冲/接口。引文：“Conventional sample-and-hold-amplifier- less (SHA-less) pipeline ADCs [1], [2] utilize a dedicated sub-sampler to sp…” | p.216 |
| TI020 → TI021 | 引用语境：背景综述、仅性能对照。引文：“whereas time- interleaved (TI) ADCs [3-5] suffer from channel mismatch and interleaving spurs.” | p.222 |
| TI021 → TI030 | 引用语境：仅性能对照。引文：“JSSC’22 [10]” | p.607 |
| TI021 → TI083 | 引用语境：仅性能对照。引文：“ISSCC’24 [11]” | p.607 |
| TI022 → TI084 | 引用语境：背景综述、仅性能对照。引文：“Time-interleaved (TI) ADCs with comparable dynamic performance have been presented [1-6].” | p.615 |
| TI023 → TI010 | 引用语境：时间域量化、仅性能对照。引文：“In addition, we report the fastest voltage-domain SAR ADC slice with medium/high resolution (SNDR 45dB+) versus [17] …” | p.621 |
| TI023 → TI083 | 引用语境：交织架构/采样组织、背景综述。引文：“Time-interleaved (TI) SAR ADC architecture is preferred in the low-to-moderate resolution space to achieve >GS/s spee…” | p.621 |
| TI023 → TI084 | 引用语境：仅性能对照、背景综述。引文：“Compared to [4] and [6] with similar SNDR, our area is also signiﬁcantly smaller even with a relatively larger proces…” | p.621 |
| TI023 → TI088 | 引用语境：背景综述。引文：“In [4-6], high-speed SAR ADCs with such SNDR were reported. Often, 3 or more supply domains are utilized and tailored…” | p.621 |
| TI026 → TI027 | 引用语境：交织架构/采样组织、背景综述。引文：“A similar time-interleaving approach for a 100-MHz bandwidth ADC was also proposed in a recent work [24].” | p.189 |
| TI028 → TI015 | 引用语境：时钟/时偏、背景综述。引文：“Many timing-skew calibration techniques cannot converge with a dc input, restricting their usage [7], [8], [9], [10],…” | p.290 |
| TI028 → TI032 | 引用语境：流水/残差/噪声整形、背景综述。引文：“Using ring-amps, pipelines with 1.5-b/stage for 12b resolution without nonlinearity calibration have been reported [5…” | p.291 |
| TI028 → TI035 | 引用语境：时钟/时偏、背景综述。引文：“Many timing-skew calibration techniques cannot converge with a dc input, restricting their usage [7], [8], [9], [10],…” | p.290 |
| TI028 → TI039 | 引用语境：时钟/时偏、背景综述。引文：“Many timing-skew calibration techniques cannot converge with a dc input, restricting their usage [7], [8], [9], [10],…” | p.290 |
| TI028 → TI053 | 引用语境：时钟/时偏、背景综述。引文：“Many timing-skew calibration techniques cannot converge with a dc input, restricting their usage [7], [8], [9], [10],…” | p.290 |
| TI028 → TI060 | 引用语境：比较器/SAR逻辑。引文：“To save the flash ADC power, a 3-stage dynamic compara- tor, the same as the design in [29], is selected [Fig. 16(a)].” | p.295 |
| TI028 → TI089 | 引用语境：交织架构/采样组织、仅性能对照。引文：“the pipelined and time-interleaved SAR (TI-SAR) hybrid architecture has been proposed in [12]. It places a TI-SAR at …” | p.290 |
| TI031 → TI015 | 引用语境：时钟/时偏、数字校准/失配。引文：“On the contrary, digital-domain calibration can include all the timing skews, but it suffers from a huge computationa…” | p.89 |
| TI031 → TI039 | 引用语境：时钟/时偏、背景综述。引文：“Randomization of the sampling frequency of the ADCREF [20] can spread the spurs from the ADCREF into noise, but the p…” | p.89 |
| TI031 → TI053 | 引用语境：时钟/时偏、数字校准/失配。引文：“Even though using a Flash ADC is a good approach [6], [7], the linearity requirement for it is quite stringent accord…” | p.90 |
| TI031 → TI059 | 引用语境：交织架构/采样组织、时钟/时偏。引文：“many state-of-the-art time-interleaved (TI) ADCs have utilized SAR ADCs for sub-channel with good power efﬁciency [5]…” | p.89 |
| TI031 → TI067 | 引用语境：背景综述。引文：“converters (ADCs) are required to have a higher con- version rate than ever due to the widened signal band- width [1]…” | p.89 |
| TI031 → TI090 | 引用语境：时钟/时偏。引文：“Analog-domain cal- ibration usually requires dedicated input signals, such as clock [7], [11] or known sinusoid input…” | p.89 |
| TI031 → TI093 | 引用语境：仅性能对照。引文：“N.-L. Dortz [19] ISSCC14” | p.96 |
| TI034 → TI040 | 引用语境：交织架构/采样组织、流水/残差/噪声整形、仅性能对照。引文：“time interleav- ing (TI) is ﬁrst introduced into the NS SAR in [11] using an error-feedback (EF) architecture.” | p.78 |
| TI035 → TI058 | 引用语境：时钟/时偏、背景综述。引文：“mismatch in analog by tuning the sampling clock’s delay line [1], [2], [4], [7]–[13] or by subtracting the timing- sk…” | p.15 |
| TI035 → TI059 | 引用语境：时钟/时偏、背景综述。引文：“The use of a reference channel is one of the effective ways to calibrate the timing mismatch in the background [6]–[8…” | p.16 |
| TI035 → TI066 | 引用语境：时钟/时偏、背景综述。引文：“This allows the digital backend timing (DET) detection block to estimate the timing skew based on the difference [8],…” | p.16 |
| TI035 → TI089 | 引用语境：时钟/时偏、背景综述。引文：“Those previous works all estimate the timing skew in the digital domain and then correct the timing mismatch in analo…” | p.15 |
| TI039 → TI053 | 引用语境：时钟/时偏、背景综述。引文：“Later works extended the technique to treating the timing- skew errors [2]–[4]. In [2], the input derivative informat…” | p.105 |
| TI039 → TI055 | 引用语境：时钟/时偏、交织架构/采样组织。引文：“A shift register is used to generate the multiphase clock signals that drive the four sub-ADCs [14].” | p.109 |
| TI039 → TI059 | 引用语境：时钟/时偏、背景综述。引文：“In [2], the input derivative information is extracted by two slow-but-accurate ref. ADCs; the skew is then estimated …” | p.105 |
| TI039 → TI066 | 引用语境：时钟/时偏、背景综述。引文：“In [3] and [4], a full-speed, low-resolution ref. ADC, which is free of any timing error, is used as the timing refer…” | p.105 |
| TI041 → TI043 | 引用语境：仅性能对照。引文：“Unfortunately, the large analog signal bandwidth of at least 32 GHz for 64-Gbd systems and 50 GHz for 96-Gbd systems …” | p.22 |
| TI045 → TI052 | 引用语境：交织架构/采样组织、背景综述。引文：“Besides, such type of ADCs are often adopted for highly time interleaving [1] where its immunity to process-voltage-t…” | p.1 |
| TI045 → TI066 | 引用语境：数字校准/失配。引文：“Unlike [17] and [18], the calibration feedback is done in real time without any statistical computation.” | p.7 |
| TI045 → TI072 | 引用语境：比较器/SAR逻辑、参考/CDAC网络。引文：“Some reported speed enhancement techniques, such as comparator interleaving [3] and multi-bit per cycle conversion sc…” | p.1 |
| TI046 → TI053 | 引用语境：时钟/时偏、背景综述。引文：“So far, background timing-skew calibration techniques are widely reported [5]–[14]. Though they do not need any expli…” | p.2 |
| TI046 → TI059 | 引用语境：时钟/时偏、输入缓冲/接口、背景综述。引文：“In [5], two extra redundant sub-ADCs are employed to estimate the timing skews and align the sampling edges, however,…” | p.1 |
| TI046 → TI066 | 引用语境：时钟/时偏、背景综述。引文：“So far, background timing-skew calibration techniques are widely reported [5]–[14]. Though they do not need any expli…” | p.2 |
| TI046 → TI068 | 引用语境：时钟/时偏、背景综述。引文：“So far, background timing-skew calibration techniques are widely reported [5]–[14]. Though they do not need any expli…” | p.2 |
| TI046 → TI090 | 引用语境：时钟/时偏、背景综述。引文：“Since the proposed calibration technique uses the slope of RC-filtered clock as a timing reference and estimates with…” | p.5 |
| TI047 → TI058 | 引用语境：时钟/时偏、背景综述。引文：“The timing skew calibration [8]–[10] of the 7-GHz clocks and the gain/offset calibration of the 875-MHz sub-ADC insta…” | p.5 |
| TI048 → TI067 | 引用语境：参考/CDAC网络、背景综述。引文：“Another approach to address this issue in literature is using DAC switching schemes that optimize the current drawn f…” | p.1 |
| TI058 → TI059 | 引用语境：时钟/时偏、背景综述。引文：“Numerous timing-mismatch techniques have been proposed for interleaved ADCs [5], [7], [9]–[11], [13], [16], [19]. Amo…” | p.2 |
| TI058 → TI095 | 引用语境：仅性能对照。引文：“Table I compares our prototype’s performance to that of recent gigahertz ADCs with an SNDR range of 44 to 49 dB.” | p.9 |
| TI059 → TI073 | 引用语境：交织架构/采样组织、背景综述。引文：“Time-interleaving of 16 two-step SAR ADCs was used in [16] to achieve 7.7 effective bits at 1.35 GS/s. This architect…” | p.1 |
| TI062 → TI075 | 引用语境：背景综述、数字校准/失配、交织架构/采样组织。引文：“based on pipelining [4] or SAR [5] are also being” | p.1 |
| TI065 → TI075 | 引用语境：背景综述、数字校准/失配。引文：“based on pipelining [3] or SAR [4] are also being” | p.1 |
| TI066 → TI078 | 引用语境：背景综述、时钟/时偏。引文：“can range from a sample rate and bit resolution of 1 GS/s and 11-bits [1] to over 10 GS/s and 4-bits [2].” | p.1 |
| TI067 → TI073 | 引用语境：背景综述、交织架构/采样组织、采样开关/自举、输入缓冲/接口、时钟/时偏。引文：“Fig. 2. Time Interleaved ADC architectures: (a) Hierarchical, e.g., [4], and (b) Pipelined without T/H hierarchy, e.g…” | p.2 |
| TI067 → TI075 | 引用语境：背景综述、交织架构/采样组织、时钟/时偏。引文：“approaches have been used in [26], [29], [30] but suffer from bandwidth limitations.” | p.2 |
| TI070 → TI078 | 引用语境：交织架构/采样组织、输入缓冲/接口。引文：“each secondary sample-and-hold ampliﬁer uses a 25–75 clocking scheme as presented in [7], so that only one ampliﬁer i…” | p.1 |
| TI094 → TI073 | 引用语境：背景综述、流水/残差/噪声整形。引文：“The combination of pipelining and SAR-techniques can be advantageous at this point, as shown in [5]–[8].” | p.1 |
| TI003 → TI005 | 引用语境：交织架构/采样组织、时钟/时偏、输入缓冲/接口。引文：“A single 1st-rank T/H in the hierarchical interleaver [3] is essential to avoid TI skew and bandwidth mismatch errors.” | p.1 |
| TI005 → TI007 | 引用语境：仅性能对照、时钟/时偏、数字校准/失配、采样开关/自举。引文：“Zhang et al. [20] demonstrate very similar 38-dB SNDR at fIN = 30 GHz with fS = 72 GS/s.” | p.2 |
| TI005 → TI052 | 引用语境：背景综述。引文：“References [10], [11], [15], [16], [17], [18], [19], and [20] demonstrated fS ≥62 GS/s, making them possible candidat…” | p.2 |
| TI009 → TI013 | 引用语境：时钟/时偏、数字校准/失配、背景综述。引文：“A variety of stationary conditions on the input signal are often required in prior background timing skew calibration…” | p.1 |
| TI009 → TI014 | 引用语境：时钟/时偏、数字校准/失配、背景综述。引文：“The detection of the offset and gain mismatches is relatively straightforward [2], [3],” | p.1 |
| TI012 → TI052 | 引用语境：背景综述、数字校准/失配。引文：“Another four works can meet the ENOB and sampling rate requirements of 112-Gb/s DP-16-QAM modulation format [10], [14…” | p.87 |
| TI024 → TI043 | 引用语境：背景综述、采样开关/自举、仅性能对照。引文：“mostly use time inter- leaved (TI) ADCs to achieve low-power and high-speed operation [1], [2], [3], [4], [5], [6], […” | p.1 |
| TI043 → TI052 | 引用语境：输入缓冲/接口、交织架构/采样组织、背景综述。引文：“The higher input capacitance decreases the achievable 3-dB analog bandwidth, as can be seen, e.g., in [3] and [5].” | p.1 |
| TI047 → TI052 | 引用语境：时钟/时偏、数字校准/失配。引文：“The timing skew calibration [8]–[10] of the 7-GHz clocks and the gain/offset calibration of the 875-MHz sub-ADC insta…” | p.5 |
| TI052 → TI092 | 引用语境：交织架构/采样组织、背景综述、仅性能对照。引文：“Two different approaches for sampling the input signal onto the sub-ADCs are used. Charge-based sampling is implement…” | p.1 |
| TI057 → TI066 | 引用语境：时钟/时偏、数字校准/失配、仅性能对照。引文：“The cross-correla- tion-based calibration heavily relies on the statistics of the input signal [12].” | p.1 |
| TI068 → TI066 | 引用语境：时钟/时偏、数字校准/失配、背景综述。引文：“TI ADCs with multiple A/D channels can achieve a sam- pling rate higher than 10 GS/s [7]–[11]. Different types of A/D…” | p.1 |
| TI001 → TI047 | 引用语境：背景综述。引文：“” | p.? |
| TI001 → TI052 | 引用语境：交织架构/采样组织。引文：“ling front end is the key bottleneck limiting the speed, bandwidth, and power eﬃciency of TI ADCs. For the choice of …” | p.1 |
| TI001 → TI012 | 引用语境：交织架构/采样组织。引文：“m the large interleaving number and the severe requirements on sampling performance of all interleaved channels. At t…” | p.2 |
| TI001 → TI024 | 引用语境：交织架构/采样组织。引文：“m the large interleaving number and the severe requirements on sampling performance of all interleaved channels. At t…” | p.2 |
| TI001 → TI050 | 引用语境：时间域量化。引文：“” | p.? |
| TI001 → TI058 | 引用语境：时间域量化。引文：“” | p.? |
| TI001 → TI021 | 引用语境：时间域量化、背景综述。引文：“2. Top architecture and operation timing of the proposed TI ADC. however, they suﬀer from severe mismatches and poor …” | p.2 |
| TI001 → TI038 | 引用语境：交织架构/采样组织。引文：“t conversion speed comes to >20 GS/s, it suﬀers from the large interleaving number and the severe requirements on sam…” | p.2 |
| TI001 → TI029 | 引用语境：交织架构/采样组织、采样开关/自举。引文：“m the large interleaving number and the severe requirements on sampling performance of all interleaved channels. At t…” | p.2 |
| TI001 → TI055 | 引用语境：交织架构/采样组织。引文：“m the large interleaving number and the severe requirements on sampling performance of all interleaved channels. At t…” | p.2 |
| TI016 → TI053 | 引用语境：时钟/时偏、数字校准/失配、背景综述。引文：“2 到广泛研究，代表性方法包括 1 GS/s TI-SAR ADC 的后台时序校正 [6]、基于方差的快速估计 [7]、与输 入信号无关的校准 [8] 以及基于自相关的校准 [9]。 这些方法主要面向估计精度、收敛速度和对输入…” | p.3 |
| TI016 → TI015 | 引用语境：时钟/时偏、数字校准/失配、背景综述。引文：“2 到广泛研究，代表性方法包括 1 GS/s TI-SAR ADC 的后台时序校正 [6]、基于方差的快速估计 [7]、与输 入信号无关的校准 [8] 以及基于自相关的校准 [9]。 这些方法主要面向估计精度、收敛速度和对输入…” | p.3 |
| TI016 → TI004 | 引用语境：时钟/时偏、数字校准/失配、背景综述。引文：“2 到广泛研究，代表性方法包括 1 GS/s TI-SAR ADC 的后台时序校正 [6]、基于方差的快速估计 [7]、与输 入信号无关的校准 [8] 以及基于自相关的校准 [9]。 这些方法主要面向估计精度、收敛速度和对输入…” | p.3 |
| TI016 → TI006 | 引用语境：仅性能对照。引文：“10 快速时间偏斜 校准 [8] 40 TI- SAR 0.5 10 与输入无关的 后台时间校准 [9] 28 TI- SAR 1 11 高精度时间偏 斜后台校准 [10] 7 Pipe- SAR 1…” | p.4 |
| TI053 → TI066 | 引用语境：时钟/时偏、数字校准/失配。引文：“that minimizes the variance of the DLSAR, VAR(DLSAR), is computed. Because the computation processes only small signa…” | p.536 |
| TI091 → TI093 | 引用语境：数字校准/失配、背景综述。引文：“, which has inevitably increased power consumption. Despite the advantages of TI structures, power consumption is inc…” | p.666 |
| TI091 → TI072 | 引用语境：参考/CDAC网络。引文：“ing energy comparison with previously reported architectures. The average DAC switching energy of our architecture is…” | p.666 |
| TI057 → TI068 | 引用语境：时钟/时偏、数字校准/失配。引文：“-power operation with timing-skew calibration to meet the skew specifications of 200fsrms for 6b resolution and 10GHz…” | p.530 |
| TI057 → TI066 | 引用语境：时钟/时偏。引文：“meet the skew specifications of 200fsrms for 6b resolution and 10GHz input signals. Instead of using software calibra…” | p.530 |

## 阅读动作建议
1. 对目标论文先看“该文引用的前作”，筛选它拿来做 benchmark 还是做电路机制对照。
2. 再点“本批中引用它的后续”，看后作在正文 Ref 对应的那一段究竟批评了哪里、改进了什么。
3. 如果未来确认电路的同源拓扑和明确作者表述，另外建立经过证据核验的机制继承边；不要直接由书目引用升级为因果关系。
