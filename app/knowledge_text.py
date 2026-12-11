"""Small, PDF-free text helpers for searching the existing TI-ADC cards."""
import re
import unicodedata


SUPPLEMENT_IDS = {
    "2026_Ye_FIR_Matrix_Digital_Skew_FPGA.pdf": "S001",
    "2026_Linnhoff_18way_12bit_6GSps_SAR.pdf": "S002",
    "2025_Liu_3p5GSps_11bit_SAR_Original_Prototype.pdf": "S003",
    "2026_Mabilangan_RPR_MAD_Onchip_Calibration.pdf": "S004",
    "2024_Gu_1p2GSps_Derivative_Skew_Calibration.pdf": "S005",
    "2025_Gu_Timing_Skew_Calibration_Review.pdf": "S006",
    "2025_Pu_Windowed_Autocorrelation_Skew.pdf": "S007",
    "2022_Be_900MSps_Programmable_TI_SAR_On_Chip_Calibration_AAM.pdf": "S008",
    "2026_Yu_Li_5GSps_PipelineSAR_Background_Offset.pdf": "S009",
    "2026_Yuan_Chinese_TIADC_Pearson_Timing_Calibration.pdf": "S010",
    "2026_Sahoo_Manganaro_Timing_Skew_Correlation_arXiv_v1.pdf": "S011",
    "2026_Guichemerre_Interleaving_Mismatch_Spectra_arXiv_v2.pdf": "S012",
    "06515148.pdf": "S013",
}
ALIASES = [
    (("时偏", "时钟偏差", "时序偏差", "时间偏差", "采样时差", "时间失配", "skew"), ("skew", "时偏", "时差")),
    (("参考通道", "参考通路", "参考子", "reference"), ("reference", "referenc", "参考")),
    (("校准", "校正", "calibration", "calibrate"), ("calibrat", "校准", "校正")),
    (("后台", "background"), ("background", "后台")),
    (("前台", "foreground"), ("foreground", "前台")),
    (("功耗", "功率", "power"), ("power", "功耗")),
    (("收敛", "convergence", "converge"), ("converg", "收敛")),
    (("失调", "offset"), ("offset", "失调")),
    (("增益", "gain"), ("gain", "增益")),
    (("导数", "derivative"), ("derivat", "导数")),
    (("相关", "correlation"), ("correlat", "相关")),
    (("自相关", "autocorrelation"), ("autocorrelat", "自相", "相关")),
    (("采样", "sampling"), ("sampl", "采样")),
    (("交织", "interleaved", "interleaving"), ("interleav", "交织")),
    (("延时线", "可变延时", "delay line"), ("delay", "延时")),
    (("滤波", "filter"), ("filter", "滤波")),
    (("片上", "on-chip", "on chip", "onchip"), ("onchip", "片上")),
    (("片外", "off-chip", "off chip", "offchip"), ("offchip", "片外")),
    (("比较器", "comparator"), ("comparator", "比较", "较器")),
]
STOPWORDS = {"the", "and", "for", "what", "which", "how", "with", "from", "does", "this", "that", "are", "use", "using", "paper", "papers", "method", "methods", "based", "between", "about", "after", "before", "can", "its", "has", "were"}
STEMS = ("calibrat", "converg", "derivat", "correlat", "autocorrelat", "sampl", "interleav", "referenc", "consum", "dissipat")


def stem(word: str) -> str:
    return next((prefix for prefix in STEMS if word.startswith(prefix)), word)


def tokenize(text: str) -> list[str]:
    text = unicodedata.normalize("NFKC", text).casefold()
    text = re.sub(r"\bon[\s-]+chip\b", " onchip ", text)
    text = re.sub(r"\boff[\s-]+chip\b", " offchip ", text)
    tokens = []
    for item in re.findall(r"[a-z]+\d*|\d+(?:\.\d+)?|[\u3400-\u9fff]+", text):
        if re.fullmatch(r"[\u3400-\u9fff]+", item):
            tokens.extend(item[i:i + 2] for i in range(max(1, len(item) - 1)))
        else:
            tokens.append(stem(item))
    return tokens


def concept_groups(question: str) -> list[set[str]]:
    q = unicodedata.normalize("NFKC", question).casefold()
    groups = []
    for triggers, alternatives in ALIASES:
        if any(t in q for t in triggers):
            groups.append(set(alternatives))
    for word in re.findall(r"[a-z]+\d*|\d+(?:\.\d+)?", q):
        if word in STOPWORDS or len(word) < 2:
            continue
        value = stem(word)
        if any(value in group for group in groups):
            continue
        if value in {"time", "timing"} and any("skew" in group for group in groups):
            continue
        groups.append({value})
    if not groups:
        groups = [{x} for x in tokenize(q) if len(x) >= 2]
    return groups[:20]


def clean_markdown(text: str) -> str:
    text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", text, count=1, flags=re.S)
    text = re.sub(r"!\[[^\]]*\]\(data:image/[^)]*\)", " ", text, flags=re.S | re.I)
    text = re.sub(r"data:image/[^;\s]+;base64,[A-Za-z0-9+/=\s]+", " ", text, flags=re.I)
    text = re.sub(r"!\[\[[^\]]+\]\]", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"(?i)file:///[^\s)]+", " ", text)
    text = re.sub(r"(?i)[a-z]:[\\/][^\n`]+", " ", text)
    text = text.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"(?im)^.*(?:authorized licensed use limited to|downloaded on .*from ieee xplore).*$", "", text)
    text = re.sub(r"[ \t]+", " ", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()
