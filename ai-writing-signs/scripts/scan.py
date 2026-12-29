#!/usr/bin/env python3
"""Find literal signs of AI writing in a text file. Usage: scan.py FILE (or - for stdin)

It only matches fixed strings and patterns. It gives no verdict and no score.
"""
import re
import sys

I = re.IGNORECASE
# Arabic vowel marks and tatweel, removed before matching so that "دوراً" and "دورا" match alike.
ARABIC_MARKS = re.compile("[\u0640\u064b-\u0652\u0670]")
CONCLUSIVE = {
    "ChatGPT markup": r"contentReference|oaicite|oai_citation|(?:cite)?turn\d+(?:search|image|news|file)\d+|attributableIndex",
    "Gemini markup": r"\[cite:\s*[\d,\s]+\]|\[span_\d+\]|\(start_span\)|\(end_span\)",
    "Grok markup": r"grok[_-]card|grok_render_citation_card_json",
    "DeepSeek markup": r"【\d+†[^】]*】",
    "Perplexity markup": r"\[attached_file:\d+\]|\[web:\d+\]|ppl-ai-file-upload",
    "writing block markup": r":::writing\{",
    "model self-reference": r"\bas an AI language model\b|\bas a large language model\b|\bas of my last (?:knowledge|training) update\b|\bup to my last training update\b",
}
STRONG = {
    "tracking tag (proves the link's origin, not the text's)": r"utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com",
    "chat reply": r"\bI hope this helps\b|\bCertainly!|\bOf course!|\bYou're absolutely right\b|\bis there anything else\b|\bWould you like me to\b|آمل أن (?:يكون هذا مفيد|يفيدك)|هل ترغب في أن|\bبالتأكيد\s*!|\bإليكم?\s+(?:ال)?(?:مسودة|نص|نسخة|صياغة|قائمة|ملخص|إعلان|رسالة)\b",
    "placeholder": r"INSERT_\w*URL\w*|\b20\d\d-xx-xx\b|example\.com/\w+|\[(?:Your|Insert|Company|Add)\b[^\]\n]*\]",
    "wikitext code fence": r"```\s*wikitext",
    "broken category": r"\[\[Category (?!:)[^\]:]+\]\]",
}
PATTERN = {
    "negative parallelism": r"\bnot (?:just|only|merely)\b[^.!?\n]{1,120}?(?:\bbut\b|\bit['’]s\b)|\brather than\b|(?:ليس|ليست) (?:مجرد|فقط)|\b[وف]?لا [يت]قتصر(?:[ \t]+[^\s.!?؟،]+){0,4}?[ \t]+على\b",
    "inflated importance": r"\b(?:is|as) a testament to\b|\b(?:crucial|pivotal|vital|key|significant) (?:role|moment)\b|\bturning point\b|\bevolving landscape\b|\bindelible mark\b|\bsetting the stage for\b|\bdeeply rooted\b|نقلة نوعية|\b[وفبكل]{0,2}(?:ال)?(?:دورا?|ركيزة|مكانة|أهمية|خطوة|لحظة) (?:ال)?(?:محوري|جوهري|حيوي)(?:ة|ا)?\b|علامة فارقة",
    "avoided is/has": r"\b(?:serves?|stands?|functions?|operates?) as\b|\bboasts?\b",
    "-ing tail": r",\s+(?:highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|contributing to|fostering|cultivating|encompassing|enhancing|showcasing)\b|مما (?:يعكس|يسهم|يساهم|يعزز)",
    "vague attribution": r"\b(?:experts|observers|critics|scholars) (?:argue|say|note|have cited)\b|\bindustry reports\b|يرى (?:الخبراء|المراقبون|الباحثون)|تشير الدراسات",
    "vague connection": r"\bassociated with\b|\bconnected (?:to|with)\b|\bin (?:connection|association) with\b",
    "source disclaimer": r"\bdoes not (?:by itself )?establish\b|\bnot (?:widely|publicly) (?:available|documented|disclosed)\b|\bdetails are (?:limited|scarce)\b|\bimportant to note\b|من (?:المهم|الجدير)(?: الإشارة| بالذكر)",
    "stock conclusion": r"\bdespite (?:these|its)\b[^.\n]{0,80}\bchallenges\b|\bin (?:conclusion|summary)\b|\bfuture outlook\b|في الختام",
    "stock opener": r"في عالمنا (?:المتسارع|اليوم|المعاصر)|في عالم (?:يتسارع|متسارع)|في ظل التطور(?:ات)? (?:المتسارع|السريع)ة?",
    "online presence": r"\b(?:active|strong) (?:social media|digital|online) presence\b",
}
VOCAB = r"\b(?:additionally|align(?:s|ed)? with|bolster(?:ed|s)?|crucial|deep dive|delv(?:e|es|ed|ing)|emphasi[sz]ing|enduring|enhanc(?:e|es|ed|ing)|foster(?:s|ed|ing)?|garner(?:s|ed)?|highlight(?:s|ed|ing)|interplay|intricat(?:e|ely)|intricacies|landscape|meticulous(?:ly)?|pivotal|robust|showcas(?:e|es|ed|ing)|tapestry|testament|underscor(?:e|es|ed|ing)|valuable|vibrant)\b"


def report(title, rules, text):
    hits = [(n, m) for n, p in rules.items() for m in re.finditer(p, text, I)]
    print(f"\n{title}: {len(hits)}")
    for name, m in sorted(hits, key=lambda h: h[1].start()):
        line = text.count("\n", 0, m.start()) + 1
        print(f"  line {line}  {name}: {' '.join(m.group(0).split())[:110]}")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "-":
        text = sys.stdin.buffer.read().decode("utf-8", "replace")
    else:
        with open(sys.argv[1], encoding="utf-8", errors="replace") as f:
            text = f.read()
    text = ARABIC_MARKS.sub("", text)
    words = len(re.findall(r"\w+", text))
    print(f"words: {words}")
    report("CONCLUSIVE", CONCLUSIVE, text)
    report("STRONG", STRONG, text)
    report("PATTERNS (judge in context)", PATTERN, text)
    counts = {}
    for m in re.finditer(VOCAB, text, I):
        counts[m.group(0).lower()] = counts.get(m.group(0).lower(), 0) + 1
    print(f"\nVOCABULARY: {sum(counts.values())} (only density matters)")
    for w, n in sorted(counts.items(), key=lambda x: (-x[1], x[0])):
        print(f"  {w}: {n}")
    # Counted outside the f-string: Python before 3.12 allows no backslash inside one.
    formatting = {
        "em dashes": text.count("\u2014"),
        "curly quotes/apostrophes": len(re.findall("[“”‘’]", text)),
        "**bold**": len(re.findall(r"[*][*][^*\n]+[*][*]", text)),
        "# headings": len(re.findall(r"^#{1,6} ", text, re.M)),
        "bold-header bullets": len(re.findall(r"^\s*(?:[-*•]|\d+[.])\s+[*][*][^*\n]+[*][*]", text, re.M)),
    }
    print("\nWEAK FORMATTING (never enough alone)")
    for name, n in formatting.items():
        print(f"  {name}: {n}")
    print("\nNo hits does not mean human-written. Read the text for the signs no pattern can match.")


if __name__ == "__main__":
    main()
