"""롤플레이 원본(data/rp-src/<cat>.txt) → 앱 데이터(data/rp-<cat>.json) 변환 + 검사

형식
=== 아이디 | 제목 | 설명 | 내 역할 | 상대 역할
M 미션1 | 미션2 | 미션3
P 패턴1 ; 패턴2 ; ...
N 장면 안내
> 상대 대사(영어) | 한국어
< 할 말(한국어 지시) | 패턴 | 미션번호(1~3, 없으면 -) | 필수표현1 ;; 필수표현2 | 모범답1 || 모범답2 | 되묻기(영어) = 한국어 || ...
{  갈림길 시작,  |  다음 갈림길,  }  끝
필수표현은 정규식(대소문자 무시). 모범답은 반드시 모든 필수표현을 통과해야 함.
"""
import json, re, sys, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = ["daily", "travel", "business", "phone", "smalltalk", "medical", "career"]


def parse(path, cat):
    out, sc, stack, errs = [], None, None, []
    for n, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        tag, rest = line[0], line[1:].strip()
        if line.startswith("==="):
            f = [x.strip() for x in line[3:].split("|")]
            if len(f) != 5:
                errs.append(f"{path}:{n} 시나리오 머리말은 5칸")
                continue
            sc = {"id": f[0], "cat": cat, "title": f[1], "desc": f[2], "me": f[3], "partner": f[4], "missions": [], "patterns": [], "steps": []}
            out.append(sc)
            stack = [sc["steps"]]
        elif tag == "M":
            sc["missions"] = [{"id": f"m{i+1}", "t": t.strip()} for i, t in enumerate(rest.split("|"))]
        elif tag == "P":
            sc["patterns"] = [p.strip() for p in rest.split(";")]
        elif tag == "N":
            stack[-1].append({"n": rest})
        elif tag == ">":
            en, ko = [x.strip() for x in rest.split("|")]
            stack[-1].append({"p": en, "pk": ko})
        elif tag == "<":
            f = [x.strip() for x in rest.split(" | ")]
            if len(f) != 6:
                errs.append(f"{path}:{n} 내 차례는 6칸 ({len(f)})")
                continue
            me = {"ko": f[0], "pat": f[1], "must": [m.strip() for m in f[3].split(";;")], "models": [m.strip() for m in f[4].split("||")],
                  "re": [[a.strip() for a in r.split("=")] for r in f[5].split("||")]}
            if f[2] != "-":
                me["mission"] = "m" + f[2]
            stack[-1].append({"me": me})
        elif line == "{":
            br = {"branch": [[]]}
            stack[-1].append(br)
            stack.append(br["branch"][0])
        elif line == "|":
            stack.pop()
            br = stack[-1][-1]["branch"]
            br.append([])
            stack.append(br[-1])
        elif line == "}":
            stack.pop()
        else:
            errs.append(f"{path}:{n} 알 수 없는 줄: {line[:40]}")
    return out, errs


def paths(steps):
    """갈림길마다 가능한 모든 진행 경로"""
    res = [[]]
    for st in steps:
        if "branch" in st:
            res = [r + p for r in res for b in st["branch"] for p in paths(b)]
        else:
            res = [r + [st] for r in res]
    return res


def check(sc):
    errs = []
    for p in paths(sc["steps"]):
        got = {st["me"].get("mission") for st in p if "me" in st}
        miss = {m["id"] for m in sc["missions"]} - got
        if miss:
            errs.append(f"{sc['id']}: 어떤 경로에서 미션 {sorted(miss)} 달성 불가")
        for st in p:
            if "me" not in st:
                continue
            me = st["me"]
            for r in me["must"]:
                try:
                    re.compile(r, re.I)
                except re.error as e:
                    errs.append(f"{sc['id']}: 정규식 오류 {r}: {e}")
            for m in me["models"]:
                for r in me["must"]:
                    if not re.search(r, m, re.I):
                        errs.append(f"{sc['id']}: 모범답이 필수표현 불통과 [{r}] ← {m}")
            for r in me["re"]:
                if len(r) != 2:
                    errs.append(f"{sc['id']}: 되묻기 형식 오류 {r}")
    return sorted(set(errs))


if __name__ == "__main__":
    total, bad = 0, []
    for cat in CATS:
        src = os.path.join(ROOT, "data", "rp-src", cat + ".txt")
        if not os.path.exists(src):
            continue
        scs, errs = parse(src, cat)
        for sc in scs:
            errs += check(sc)
        bad += errs
        total += len(scs)
        json.dump(scs, open(os.path.join(ROOT, "data", f"rp-{cat}.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print(f"{cat}: {len(scs)}개 시나리오, 내 차례 {sum(1 for s in scs for p in [s['steps']] for x in json.dumps(p).split('\"me\"')[1:])}회")
    print(f"합계 {total}개")
    print("\n".join(bad) if bad else "검사 통과")
    sys.exit(1 if bad else 0)
