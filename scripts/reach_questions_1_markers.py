import re
I = re.I | re.S
def s(p): return re.compile(p, I)
def norm(t):  # drop TeX wrappers so "$300\\,\\mathrm{m}$" reads "300 m"
    t = re.sub(r"\\(?:mathrm|text|textrm)\s*\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\[,;:! ]|~|\$", " ", t)
    return t
_M300 = s(r"(?<![\d.])300\s*(?:m\b|米|metre|meter)")
_TRAIL = s(r"\btrail\b.{0,200}\bcolder|小路|小径|山路")
_K4 = s(r"(?<![\d.])4\s*(?:km|公里|千米|kilomet)")
_GO = s(r"where\b.{0,80}\b(?:go|went|appears?)\b|去哪|到哪(?:里|儿)?去|哪里去|体现")
_HT = s(r"height|metres|meters|\b300\b|climb|高度|米")
_GONE = s(r"(?:height|300\s*m).{0,60}(?:nowhere|no longer|disappear|vanish|not (?:in|visible|appear|show))|no height in|没有出现|不见")
_DID2 = s(r"did you do (?:to|with) (?:the|those|these) two numbers|两个数.{0,12}(?:做了|运算)")
_STEEP = s(r"steeper|更陡")
_STEEPQ = s(r"same mountain|change|stay|同一|变")
_THERM = s(r"thermometer|温度计")
_MAP = s(r"\bmap\b|地图")
_TELL = s(r"tell|supply|someone|somebody|告诉|别人|他人")
_BUILD = s(r"what (?:do you (?:now )?think|does) it means? to (?:build|make|combine)\b.{0,30}\brates?|(?:怎么|如何)?理解.{0,20}(?:用|由|把)?两个.{0,10}率.{0,10}(?:构建|构造|建立|组合|合成)|(?:构建|构造|建立|组合|合成).{0,20}两个.{0,10}率.{0,20}(?:意味|意思|理解)")
MARKERS = {
    1: lambda t: _M300.search(norm(t)) and (_K4.search(norm(t)) or _TRAIL.search(t)),
    2: lambda t: (_HT.search(t) and (_GO.search(t) or _GONE.search(t))) or _DID2.search(t),
    3: lambda t: _STEEP.search(t) and _STEEPQ.search(t),
    4: lambda t: _THERM.search(t) and _MAP.search(t) and _TELL.search(t),
    5: lambda t: re.search(r"cable\s*car|缆车", t, re.I),
    6: lambda t: _BUILD.search(t),
}
