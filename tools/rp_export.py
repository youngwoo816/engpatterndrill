"""롤플레이 전체 대본을 검수용 문서로 펼치기: data/rp-<cat>.json → docs/rp-review/SCRIPTS.md
사용: python3 tools/rp_build.py && python3 tools/rp_export.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = [("daily", "일상 대화"), ("travel", "여행 영어"), ("business", "비즈니스 영어"), ("phone", "전화·화상회의"),
        ("smalltalk", "스몰토크·리액션"), ("medical", "병원·약국·응급"), ("career", "면접·커리어")]


def lines(steps, sc, depth=0):
    out, ind = [], "  " * depth
    for st in steps:
        if "n" in st:
            out.append(f"{ind}- *(장면)* {st['n']}")
        elif "p" in st:
            out.append(f"{ind}- **{sc['partner']}:** {st['p']}  \n{ind}  ↳ {st['pk']}")
        elif "me" in st:
            m = st["me"]
            mis = next((x["t"] for x in sc["missions"] if x["id"] == m.get("mission")), "")
            out.append(f"{ind}- **나 ({sc['me']})** — 지시: {m['ko']}{f'  `미션: {mis}`' if mis else ''}  `패턴: {m['pat']}`")
            for a in m["models"]:
                out.append(f"{ind}  - 모범답: {a}")
            out.append(f"{ind}  - 필수표현(정규식): " + " / ".join(f"`{r}`" for r in m["must"]))
            for r in m.get("re", []):
                out.append(f"{ind}  - 못 알아들었을 때: {r[0]} ↳ {r[1]}")
        elif "branch" in st:
            for i, br in enumerate(st["branch"]):
                out.append(f"{ind}- **[갈림길 {chr(65 + i)}]**")
                out += lines(br, sc, depth + 1)
    return out


doc = ["# 롤플레이 전체 대본 (검수용, 자동 생성)", "",
       "> 이 파일은 `tools/rp_export.py`가 만든 읽기용 문서입니다. **수정은 `data/rp-src/<카테고리>.txt`에서** 하세요.", ""]
total = 0
for key, ko in CATS:
    p = os.path.join(ROOT, "data", f"rp-{key}.json")
    if not os.path.exists(p):
        continue
    scs = json.load(open(p, encoding="utf-8"))
    doc += [f"## {ko} (`data/rp-src/{key}.txt`)", ""]
    for sc in scs:
        total += 1
        doc += [f"### {sc['title']} — `{sc['id']}`", "",
                f"- 상황: {sc['desc']}", f"- 역할: 나 = {sc['me']} / 상대 = {sc['partner']}",
                f"- 미션: " + " → ".join(m["t"] for m in sc["missions"]), f"- 패턴: " + " · ".join(f"`{x}`" for x in sc["patterns"]), ""]
        doc += lines(sc["steps"], sc) + [""]
os.makedirs(os.path.join(ROOT, "docs", "rp-review"), exist_ok=True)
open(os.path.join(ROOT, "docs", "rp-review", "SCRIPTS.md"), "w", encoding="utf-8").write("\n".join(doc))
print(f"시나리오 {total}개 → docs/rp-review/SCRIPTS.md")
