"""Shared schema validator for Subvention Academy 140-module curriculum packs."""

ALLOWED_LEVELS = {"Basis", "Verdieping", "Specialist"}
ALLOWED_TEAMS = {"Alle teams", "Vastgoed", "Wonen", "Industrie", "Agrarisch", "IT", "Secretariaat"}
ALLOWED_RELATIONS = {"Alternatief", "Combineren", "Vervolgstap"}
ALLOWED_SLIDE_TYPES = {"kpi-grid", "rules-list", "signals", "case-math", "pitfalls", "workflow-stack"}
REQUIRED_TOP_KEYS = {
    "id", "code", "scheme", "track", "level", "schemeType", "allocationType",
    "title", "durationSec", "durationLabel", "estManualReadMin", "teams",
    "reviewer", "source", "legalBasis", "context", "scenes", "quiz", "onePager"
}


def _word_count(text: str) -> int:
    return len((text or "").strip().split())


def validate_module(m: dict, expected_scheme=None) -> list[str]:
    errors = []
    mid = m.get("id")
    prefix = f"Module {mid}"

    missing = REQUIRED_TOP_KEYS - set(m.keys())
    if missing:
        errors.append(f"{prefix}: missing top-level keys {sorted(missing)}")
        return errors

    if not isinstance(mid, int) or not (1 <= mid <= 140):
        errors.append(f"{prefix}: invalid id {mid!r}")
    if m["code"] != f"Module {mid}":
        errors.append(f"{prefix}: code must be 'Module {mid}', got {m['code']!r}")

    if isinstance(expected_scheme, str) and m["scheme"] != expected_scheme:
        errors.append(f"{prefix}: scheme must be {expected_scheme!r}, got {m['scheme']!r}")
    elif isinstance(expected_scheme, dict) and mid in expected_scheme and m["scheme"] != expected_scheme[mid]:
        errors.append(f"{prefix}: scheme must be {expected_scheme[mid]!r}, got {m['scheme']!r}")
    elif isinstance(expected_scheme, (set, list, tuple)) and m["scheme"] not in expected_scheme:
        errors.append(f"{prefix}: scheme {m['scheme']!r} not in {expected_scheme}")

    if m["level"] not in ALLOWED_LEVELS:
        errors.append(f"{prefix}: invalid level {m['level']!r}")

    if not isinstance(m["durationSec"], int) or not (360 <= m["durationSec"] <= 540):
        errors.append(f"{prefix}: durationSec must be int in 360..540, got {m['durationSec']!r}")

    if not isinstance(m["estManualReadMin"], int) or not (45 <= m["estManualReadMin"] <= 80):
        errors.append(f"{prefix}: estManualReadMin must be int in 45..80, got {m['estManualReadMin']!r}")

    if not isinstance(m["teams"], list) or len(m["teams"]) == 0 or not set(m["teams"]).issubset(ALLOWED_TEAMS):
        errors.append(f"{prefix}: invalid teams {m['teams']!r}")

    for sfield in ("track", "schemeType", "allocationType", "title", "durationLabel", "reviewer", "source", "legalBasis"):
        if not isinstance(m[sfield], str) or len(m[sfield].strip()) < 3:
            errors.append(f"{prefix}: empty/invalid string field {sfield}")

    # Context checks
    ctx = m["context"]
    if not isinstance(ctx, dict):
        errors.append(f"{prefix}: context must be dict")
    else:
        req_ctx = {"policyWhy", "clientSignals", "practiceCases", "pitfalls", "advisoryWorkflow", "nlBestPractice", "stackingLinks"}
        c_miss = req_ctx - set(ctx.keys())
        if c_miss:
            errors.append(f"{prefix}: context missing keys {sorted(c_miss)}")
        else:
            if not isinstance(ctx["policyWhy"], str) or len(ctx["policyWhy"].strip()) < 220:
                errors.append(f"{prefix}: policyWhy too short ({len((ctx.get('policyWhy') or '').strip())} < 220)")
            if not isinstance(ctx["nlBestPractice"], str) or len(ctx["nlBestPractice"].strip()) < 140:
                errors.append(f"{prefix}: nlBestPractice too short ({len((ctx.get('nlBestPractice') or '').strip())} < 140)")

            sigs = ctx["clientSignals"]
            if not isinstance(sigs, list) or len(sigs) != 6 or len(set(s.strip() for s in sigs if isinstance(s, str))) != 6:
                errors.append(f"{prefix}: clientSignals must have 6 unique strings")

            pcs = ctx["practiceCases"]
            if not isinstance(pcs, list) or len(pcs) != 2:
                errors.append(f"{prefix}: practiceCases must have length 2")
            else:
                pc_titles = set()
                for idx, pc in enumerate(pcs):
                    if not isinstance(pc, dict) or not {"label", "title", "sector", "investment", "calculation", "outcome"}.issubset(pc.keys()):
                        errors.append(f"{prefix}: practiceCases[{idx}] missing required keys")
                    else:
                        if any(not isinstance(pc[k], str) or len(pc[k].strip()) < 3 for k in ("label", "title", "sector", "investment", "calculation", "outcome")):
                            errors.append(f"{prefix}: practiceCases[{idx}] has empty field")
                        pc_titles.add(pc["title"].strip())
                if len(pc_titles) != 2:
                    errors.append(f"{prefix}: practiceCases must have distinct titles")

            pfs = ctx["pitfalls"]
            if not isinstance(pfs, list) or len(pfs) != 3:
                errors.append(f"{prefix}: pitfalls must have length 3")
            else:
                pf_titles = set()
                for idx, pf in enumerate(pfs):
                    if not isinstance(pf, dict) or not {"rank", "title", "risk", "recovery"}.issubset(pf.keys()):
                        errors.append(f"{prefix}: pitfalls[{idx}] missing required keys")
                    else:
                        if any(not isinstance(pf[k], str) or len(pf[k].strip()) < 2 for k in ("rank", "title", "risk", "recovery")):
                            errors.append(f"{prefix}: pitfalls[{idx}] has empty field")
                        pf_titles.add(pf["title"].strip())
                if len(pf_titles) != 3:
                    errors.append(f"{prefix}: pitfalls must have 3 distinct titles")

            wf = ctx["advisoryWorkflow"]
            if not isinstance(wf, list) or len(wf) != 4:
                errors.append(f"{prefix}: advisoryWorkflow must have length 4")
            else:
                for idx, st in enumerate(wf):
                    if not isinstance(st, dict) or not {"step", "detail"}.issubset(st.keys()):
                        errors.append(f"{prefix}: advisoryWorkflow[{idx}] missing step/detail")
                    elif not isinstance(st["step"], str) or not isinstance(st["detail"], str) or len(st["detail"].strip()) < 10:
                        errors.append(f"{prefix}: advisoryWorkflow[{idx}] invalid step/detail")

            sls = ctx["stackingLinks"]
            if not isinstance(sls, list) or len(sls) != 3:
                errors.append(f"{prefix}: stackingLinks must have length 3")
            else:
                for idx, sl in enumerate(sls):
                    if not isinstance(sl, dict) or not {"label", "relation", "targetModuleId"}.issubset(sl.keys()):
                        errors.append(f"{prefix}: stackingLinks[{idx}] missing keys")
                    else:
                        if sl["relation"] not in ALLOWED_RELATIONS:
                            errors.append(f"{prefix}: stackingLinks[{idx}] invalid relation {sl['relation']!r}")
                        tid = sl["targetModuleId"]
                        if not isinstance(tid, int) or not (1 <= tid <= 140) or tid == mid:
                            errors.append(f"{prefix}: stackingLinks[{idx}] invalid targetModuleId {tid!r}")

    # Scenes checks
    scenes = m["scenes"]
    if not isinstance(scenes, list) or len(scenes) != 6:
        errors.append(f"{prefix}: scenes must have length 6")
    else:
        total_words = 0
        for idx, sc in enumerate(scenes):
            if not isinstance(sc, dict) or not {"title", "durationSec", "citation", "spokenText", "slide"}.issubset(sc.keys()):
                errors.append(f"{prefix}: scene[{idx}] missing required keys")
                continue
            wc = _word_count(sc["spokenText"])
            total_words += wc
            if wc < 45:
                errors.append(f"{prefix}: scene[{idx}] spokenText too short ({wc} < 45 words)")
            if not isinstance(sc["durationSec"], int) or sc["durationSec"] < 20:
                errors.append(f"{prefix}: scene[{idx}] invalid durationSec")
            slide = sc["slide"]
            if not isinstance(slide, dict) or not {"type", "heading", "subheading", "items", "callout"}.issubset(slide.keys()):
                errors.append(f"{prefix}: scene[{idx}].slide missing required keys")
            else:
                if slide["type"] not in ALLOWED_SLIDE_TYPES:
                    errors.append(f"{prefix}: scene[{idx}].slide invalid type {slide['type']!r}")
                items = slide["items"]
                if not isinstance(items, list) or not (3 <= len(items) <= 5):
                    errors.append(f"{prefix}: scene[{idx}].slide.items must have 3..5 entries")
                else:
                    for i_idx, it in enumerate(items):
                        if not isinstance(it, dict) or not {"label", "value", "note", "tone"}.issubset(it.keys()):
                            errors.append(f"{prefix}: scene[{idx}].slide.items[{i_idx}] missing keys")
                if not isinstance(slide["callout"], str) or len(slide["callout"].strip()) < 8:
                    errors.append(f"{prefix}: scene[{idx}].slide.callout empty")
        if total_words < 320:
            errors.append(f"{prefix}: total spoken words {total_words} < 320")

    # Quiz checks
    quiz = m["quiz"]
    if not isinstance(quiz, list) or len(quiz) != 6:
        errors.append(f"{prefix}: quiz must have length 6")
    else:
        q_texts = set()
        for idx, q in enumerate(quiz):
            if not isinstance(q, dict) or not {"question", "options", "correct", "explanation", "citation"}.issubset(q.keys()):
                errors.append(f"{prefix}: quiz[{idx}] missing required keys")
                continue
            q_texts.add(q["question"].strip())
            opts = q["options"]
            if not isinstance(opts, list) or not (3 <= len(opts) <= 4):
                errors.append(f"{prefix}: quiz[{idx}].options must have 3..4 items")
            elif not isinstance(q["correct"], int) or not (0 <= q["correct"] < len(opts)):
                errors.append(f"{prefix}: quiz[{idx}].correct out of range")
            if not isinstance(q["explanation"], str) or len(q["explanation"].strip()) < 15:
                errors.append(f"{prefix}: quiz[{idx}] explanation too short")
        if len(q_texts) != 6:
            errors.append(f"{prefix}: quiz questions inside module must be unique")

    # OnePager checks
    op = m["onePager"]
    if not isinstance(op, list) or len(op) != 8:
        errors.append(f"{prefix}: onePager must have length 8")
    else:
        for idx, card in enumerate(op):
            if not isinstance(card, dict) or not {"title", "body"}.issubset(card.keys()):
                errors.append(f"{prefix}: onePager[{idx}] missing title/body")
            elif not isinstance(card["title"], str) or not isinstance(card["body"], str) or len(card["body"].strip()) < 12:
                errors.append(f"{prefix}: onePager[{idx}] empty title/body")

    return errors


def validate_pack(modules: list[dict], expected_ids, expected_scheme=None) -> None:
    expected_ids = list(expected_ids)
    actual_ids = [m.get("id") for m in modules]
    assert actual_ids == expected_ids, f"ID mismatch: expected {expected_ids}, got {actual_ids}"

    all_errors = []
    titles = set()
    quiz_qs = set()
    spoken_texts = set()
    case_titles = set()

    for m in modules:
        all_errors.extend(validate_module(m, expected_scheme=expected_scheme))
        titles.add(m["title"].strip())
        for q in m.get("quiz", []):
            quiz_qs.add(q["question"].strip())
        for sc in m.get("scenes", []):
            spoken_texts.add(sc["spokenText"].strip())
        for pc in m.get("context", {}).get("practiceCases", []):
            case_titles.add(pc["title"].strip())

    if len(titles) != len(modules):
        all_errors.append(f"Duplicate module titles detected: {len(titles)} unique out of {len(modules)}")
    if len(quiz_qs) != len(modules) * 6:
        all_errors.append(f"Duplicate quiz questions in pack: {len(quiz_qs)} unique out of {len(modules) * 6}")
    if len(spoken_texts) != len(modules) * 6:
        all_errors.append(f"Duplicate spokenText in pack: {len(spoken_texts)} unique out of {len(modules) * 6}")
    if len(case_titles) < len(modules) * 2 - 2:
        all_errors.append(f"Too many duplicate practiceCase titles: {len(case_titles)} unique out of {len(modules) * 2}")

    if all_errors:
        raise AssertionError("Validation failed:\n" + "\n".join(all_errors[:40]))

    total_words = sum(_word_count(sc["spokenText"]) for m in modules for sc in m["scenes"])
    print(f"PACK_VALIDATED: {len(modules)} modules (IDs {expected_ids[0]}..{expected_ids[-1]}), avg spoken words/mod={total_words/len(modules):.1f}, unique quiz={len(quiz_qs)}, unique scenes={len(spoken_texts)}")
