"""학습 콘텐츠 형식 검사 (패턴 문장 · 바꿔 말하기 · 예문 · 미니 대화)
사용:
  python3 tools/content_check.py            # 7개 카테고리 전체 검사
  python3 tools/content_check.py daily      # 한 카테고리만
  python3 tools/content_check.py --baseline # 현재 구조를 기준선으로 저장 (검수 전에 한 번만)

기준선(docs/content-review/baseline.json)과 비교해 패턴 수·패턴별 문장 수가 바뀌면 실패합니다.
학습 기록은 '파일 안 문장 순서 번호'로 저장되므로 문장을 추가·삭제·이동하면 학습자 기록이 어긋납니다.
"""
import sys, re, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data") + "/"
CATS = ["daily", "travel", "business", "phone", "smalltalk", "medical", "career"]
BASE = os.path.join(ROOT, "docs", "content-review", "baseline.json")


def check_main(key):
    errs, pats, cur = [], [], None
    for n, raw in enumerate(open(D + key + ".txt", encoding="utf-8"), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## "):
            f = [x.strip() for x in line[3:].split("|")]
            if len(f) != 3 or not all(f):
                errs.append(f"{key}.txt:{n} 패턴 머리줄은 '## 패턴 | 뜻 | 팁' 3칸")
            cur = [f[0], []]
            pats.append(cur)
        elif line.startswith("# "):
            continue
        else:
            if " | " not in line:
                errs.append(f"{key}.txt:{n} ' | ' 없음: {line[:50]}")
                continue
            en, ko = line.split(" | ", 1)
            if not en.strip() or not ko.strip() or " | " in ko:
                errs.append(f"{key}.txt:{n} 문장 형식 오류: {line[:50]}")
            if cur is None:
                errs.append(f"{key}.txt:{n} 패턴 머리줄보다 먼저 나온 문장")
            else:
                cur[1].append(en.strip())
    allen = [e for _, it in pats for e in it]
    dups = sorted({e for e in allen if allen.count(e) > 1})
    if dups:
        errs.append(f"{key}.txt 중복 문장: {dups[:5]}")
    return pats, errs


def check_swap(key, P):
    errs, seen = [], set()
    for n, raw in enumerate(open(D + "swap-" + key + ".txt", encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(" | ")
        if len(parts) != 4:
            errs.append(f"swap-{key}.txt:{n} 4칸이어야 함")
            continue
        i = int(parts[0])
        seen.add(i)
        if not 1 <= i <= P:
            errs.append(f"swap-{key}.txt:{n} 패턴 번호 범위 밖 {i}")
        slots = parts[3].split(";;")
        for k, sl in enumerate(slots, 1):
            if "{%d}" % k not in parts[1] or "{%d}" % k not in parts[2]:
                errs.append(f"swap-{key}.txt:{n} 틀에 {{{k}}} 없음")
            if ":" not in sl:
                errs.append(f"swap-{key}.txt:{n} 슬롯 이름 없음")
                continue
            for o in sl.split(":", 1)[1].split(" / "):
                if "=" not in o or not o.split("=")[0].strip() or not o.split("=", 1)[1].strip():
                    errs.append(f"swap-{key}.txt:{n} 선택지 형식 오류 '{o}'")
    miss = sorted(set(range(1, P + 1)) - seen)
    if miss:
        errs.append(f"swap-{key}.txt 빠진 패턴 번호: {miss}")
    return errs


def check_forms(key, pats):
    errs, cur, cnt = [], None, {}
    for n, raw in enumerate(open(D + "forms-" + key + ".txt", encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            m = re.match(r"@(\d+) (.+)", line)
            cur = int(m.group(1))
            cnt[cur] = 0
            if not 1 <= cur <= len(pats):
                errs.append(f"forms-{key}.txt:{n} 패턴 번호 범위 밖 {cur}")
            elif m.group(2).strip() != pats[cur - 1][0]:
                errs.append(f"forms-{key}.txt:{n} 제목이 패턴과 다름 '{m.group(2)}' ≠ '{pats[cur-1][0]}' (패턴 문구를 바꿨다면 여기도 똑같이)")
            continue
        f = line.split(" | ")
        if len(f) != 3 or not all(x.strip() for x in f):
            errs.append(f"forms-{key}.txt:{n} '형태 | 영어 | 한국어' 3칸")
        if cur:
            cnt[cur] += 1
    for i in range(1, len(pats) + 1):
        if cnt.get(i, 0) != 10:
            errs.append(f"forms-{key}.txt 패턴 {i} 예문 {cnt.get(i, 0)}개 (10개여야 함)")
    return errs


def check_talk(key, P):
    errs, cur, seen = [], None, {}
    p = D + "talk-" + key + ".txt"
    if not os.path.exists(p):
        return errs
    for n, raw in enumerate(open(p, encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            cur = int(line[1:].split()[0])
            seen[cur] = 0
            continue
        f = [x.strip() for x in line.split(" | ")]
        if line.startswith("!"):
            if len(f) != 3 or not all(f):
                errs.append(f"talk-{key}.txt:{n} 실수 줄은 '! 틀린 문장 | 맞는 문장 | 설명'")
            continue
        if f[0] not in ("A", "B") or len(f) != 3 or not all(f):
            errs.append(f"talk-{key}.txt:{n} 대화 줄은 'A|B | 영어 | 한국어'")
            continue
        if f[0] == "B":
            seen[cur] = seen.get(cur, 0) + 1
    miss = [i for i in range(1, P + 1) if not seen.get(i)]
    if miss:
        errs.append(f"talk-{key}.txt 내 차례(B)가 없는 패턴: {miss}")
    return errs


def structure(pats):
    return [len(it) for _, it in pats]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    keys = args or CATS
    base = json.load(open(BASE, encoding="utf-8")) if os.path.exists(BASE) else {}
    if "--baseline" in sys.argv:
        out = {k: structure(check_main(k)[0]) for k in CATS}
        os.makedirs(os.path.dirname(BASE), exist_ok=True)
        json.dump(out, open(BASE, "w", encoding="utf-8"), indent=0)
        print("기준선 저장:", {k: f"패턴 {len(v)} · 문장 {sum(v)}" for k, v in out.items()})
        sys.exit(0)
    bad = 0
    for k in keys:
        pats, errs = check_main(k)
        P = len(pats)
        errs += check_swap(k, P) + check_forms(k, pats) + check_talk(k, P)
        if k in base and structure(pats) != base[k]:
            errs.append(f"{k}.txt 구조 변경 감지: 패턴 수 또는 패턴별 문장 수가 기준선과 다름 (문장 추가·삭제·이동 금지)")
        print(f"{k}: 패턴 {P} · 문장 {sum(len(i) for _, i in pats)} — {'통과' if not errs else f'오류 {len(errs)}건'}")
        for e in errs[:30]:
            print("   ", e)
        bad += len(errs)
    print("검사 통과" if not bad else f"오류 합계 {bad}건")
    sys.exit(1 if bad else 0)
