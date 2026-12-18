"""Evaluate the textbook and Minerva question sets against the shared index."""

import argparse
import hashlib
import json
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import closing
from dataclasses import asdict
from datetime import UTC, datetime
from statistics import mean

from langchain_openai import ChatOpenAI
from openai import APIError

from rag.cases import MINERVA_CASES, TEXTBOOK_CASES, Case
from rag.guide import GUIDE
from rag.judges import judge_case
from rag.pipeline import (
    ANSWER_MODEL,
    BOOK,
    CHAT_TIMEOUT,
    CHUNK_SIZE,
    DEFAULT_STRATEGY,
    EMBEDDING_MODEL,
    OVERLAP,
    PLAIN_PROMPT,
    RAG_PROMPT,
    ROOT,
    STRATEGIES,
    Pipeline,
)

CASE_SETS = {"textbook": TEXTBOOK_CASES, "minerva": MINERVA_CASES}


def parse_case_indices(
    dataset: str, values: list[str]
) -> dict[str, list[int]]:
    """Validate 1-based positions before opening Qdrant or calling OpenAI."""
    raw = " ".join(values).strip()
    if dataset == "all":
        example = '{"textbook":[1,3],"minerva":[2]}'
        try:
            groups = json.loads(raw)
        except json.JSONDecodeError:
            raise ValueError(f"for --dataset all, use '{example}'") from None
        if isinstance(groups, list) and len(groups) == 2:
            groups = {"textbook": groups[0], "minerva": groups[1]}
        if not isinstance(groups, dict) or groups.keys() - CASE_SETS.keys():
            raise ValueError(f"for --dataset all, use '{example}'")
    else:
        try:
            indices = (
                json.loads(raw)
                if raw.startswith("[")
                else [int(value) for value in values]
            )
        except ValueError:
            raise ValueError("use whole numbers, e.g. --cases 1 3 5") from None
        groups = {dataset: indices}

    selected = {}
    for name, cases in CASE_SETS.items():
        indices = groups.get(name, [])
        if not isinstance(indices, list) or any(
            type(i) is not int or not 1 <= i <= len(cases) for i in indices
        ):
            raise ValueError(
                f"{name} needs a list of integers from 1 to {len(cases)}"
            )
        if len(indices) != len(set(indices)):
            raise ValueError(f"duplicate case number in {name}")
        if indices:
            selected[name] = indices
    if not selected:
        raise ValueError("select at least one case")
    return selected


def matched_sections(case: Case, sources: list[dict]) -> list[str]:
    """A mention or related-HC link in another entry does not count."""
    retrieved = {(s.get("document"), s.get("section")) for s in sources}
    return [
        ref.section
        for ref in case.expected_sources
        if (ref.document, ref.section) in retrieved
    ]


def has_reference(case: Case, sources: list[dict]):
    if not case.answerable:
        return None
    if case.expected_sources:
        return len(matched_sections(case, sources)) == len(
            case.expected_sources
        )
    retrieved = {
        s["id"] for s in sources if s.get("document", BOOK.name) == BOOK.name
    }
    if case.any_reference:
        return bool(retrieved.intersection(case.reference_ids))
    return retrieved.issuperset(case.reference_ids)


def reference_passages(pipeline, case: Case):
    """Resolve the designated passages without exposing the answer key."""
    if case.expected_sources:
        return [
            pipeline.passage(pipeline.section_ids[ref.section])
            for ref in case.expected_sources
        ]
    return [pipeline.passage(i) for i in case.reference_ids]


def evaluate_case(pipeline, judge, case, strategy):
    row = asdict(case)
    try:
        row.update(pipeline.ask(case.question, strategy))
    except (APIError, ValueError, ConnectionError) as exc:
        row["error"] = type(exc).__name__
        return row
    row["reference_hit"] = has_reference(case, row["sources"])
    if case.expected_sources:
        row["matched_sections"] = matched_sections(case, row["sources"])
    row["judges"] = judge_case(
        judge,
        case.question,
        case.criteria,
        row["rag_answer"],
        row["plain_answer"],
        row["sources"],
        case.answerable,
        case.reference_answer,
    )
    if row["reference_hit"] is False:
        reference = reference_passages(pipeline, case)
        row["gold_context"] = {"sources": reference}
        try:
            row["gold_context"]["answer"] = pipeline.answer(
                case.question, reference
            )
        except (APIError, ValueError, ConnectionError) as exc:
            row["gold_context"]["error"] = type(exc).__name__
    return row


def context_control(pipeline):
    """Change one fact between two synthetic contexts. Never index either."""
    question = (
        "What check code was assigned to Example 1.41 in this worksheet?"
    )
    rows = []
    for code in ("MINT-4826", "CEDAR-9173"):
        excerpt = (
            f"In this worksheet the check code for Example 1.41 is {code}."
        )
        row = {"question": question, "excerpt": excerpt, "expected": code}
        try:
            answer = pipeline.answer(question, [{"text": excerpt}])
            row.update(answer=answer, matched=code in answer)
        except (APIError, ValueError, ConnectionError) as exc:
            row["error"] = type(exc).__name__
        rows.append(row)
    return rows


def summarize(rows):
    wins = ties = losses = 0
    section_hits = section_total = 0
    rag_scores, plain_scores = [], []
    hits, librarian, skeptic = [], [], []
    for row in rows:
        if "error" in row:
            continue
        grades = row["judges"]
        professor = grades["professor"]
        rag = professor.get("rag", {}).get("score")
        plain = professor.get("plain", {}).get("score")
        if rag is not None and plain is not None:
            rag_scores.append(rag)
            plain_scores.append(plain)
            difference = rag - plain
            wins += difference > 0
            losses += difference < 0
            ties += difference == 0
        if row["answerable"]:
            hits.append(row["reference_hit"])
            section_hits += len(row.get("matched_sections", ()))
            section_total += len(row.get("expected_sources", ()))
            if "score" in grades["librarian"]:
                librarian.append(grades["librarian"]["score"])
        if "score" in grades["skeptic"]:
            skeptic.append(grades["skeptic"]["score"])

    def average(scores):
        return round(mean(scores), 3) if scores else None

    return {
        "rag_wins": wins,
        "ties": ties,
        "rag_losses": losses,
        "graded_cases": len(rag_scores),
        "paired_cases": len(rag_scores),  # Keep older report readers working.
        "professor_rag_mean": average(rag_scores),
        "professor_plain_mean": average(plain_scores),
        "reference_hits": sum(hits),
        "answerable_retrieved": len(hits),
        "hc_sections_found": section_hits,
        "hc_sections_expected": section_total,
        "librarian_mean": average(librarian),
        "librarian_count": len(librarian),
        "skeptic_mean": average(skeptic),
        "skeptic_count": len(skeptic),
    }


def format_summary(s):
    graded = s["graded_cases"]
    noun = "question" if graded == 1 else "questions"
    lines = [
        (
            f"RAG wins {s['rag_wins']} | ties {s['ties']} | "
            f"losses {s['rag_losses']} ({graded} {noun} graded)"
        ),
        f"Reference coverage {s['reference_hits']}/{s['answerable_retrieved']}",
        "",
    ]
    for label, score, count in (
        ("Professor (RAG)", s["professor_rag_mean"], graded),
        ("Professor (Without RAG)", s["professor_plain_mean"], graded),
        ("Librarian", s["librarian_mean"], s["librarian_count"]),
        ("Skeptic", s["skeptic_mean"], s["skeptic_count"]),
    ):
        value = f"{score:.2f}/2" if score is not None else "N/A"
        lines.append(f"{label:<25}{value:>6} (n={count})")
    return "\n".join(lines)


def run(pipeline, strategy, judge_model, dataset="all", case_indices=None):
    cases = []
    for name, group in CASE_SETS.items():
        if dataset != "all" and dataset != name:
            continue
        if case_indices is None:
            cases.extend(group)
        else:
            cases.extend(group[i - 1] for i in case_indices.get(name, []))
    started = datetime.now(UTC)
    folder = ROOT / "results"
    folder.mkdir(exist_ok=True)
    path = folder / f"{started:%Y%m%dT%H%M%S%fZ}-{strategy}.json"
    # print(f"Writing {path}", flush=True)
    judge = ChatOpenAI(model=judge_model, timeout=CHAT_TIMEOUT, max_retries=2)
    report = {
        "started": started.isoformat(),
        "config": {
            "dataset": dataset,
            "case_indices": case_indices,
            "model": ANSWER_MODEL,
            "embedding_model": EMBEDDING_MODEL,
            "judge_model": judge_model,
            "strategy": strategy,
            "direct_hits": STRATEGIES[strategy],
            "chunk_size": CHUNK_SIZE,
            "overlap": OVERLAP,
            "rag_prompt": RAG_PROMPT,
            "plain_prompt": PLAIN_PROMPT,
            "source_sha256": {
                BOOK.name: hashlib.sha256(pipeline.text.encode()).hexdigest(),
                GUIDE.name: hashlib.sha256(
                    pipeline.guide_text.encode()
                ).hexdigest(),
            },
            "guide_chunking": "one passage per Markdown section",
            "guide_expansion": (
                "related sections of the highest ranked HC"
                if strategy == "window"
                else "none"
            ),
        },
        "cases": [],
    }
    completed = {}

    def save():
        report["cases"] = [completed[c.id] for c in cases if c.id in completed]
        report["summary"] = summarize(report["cases"])
        report["by_dataset"] = {
            name: summarize(
                [r for r in report["cases"] if r["dataset"] == name]
            )
            for name in sorted({c.dataset for c in cases})
        }
        temporary = path.with_suffix(".tmp")
        temporary.write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        temporary.replace(path)

    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [
            pool.submit(evaluate_case, pipeline, judge, case, strategy)
            for case in cases
        ]
        for future in as_completed(futures):
            row = future.result()
            completed[row["id"]] = row
            save()
            print(
                row["id"],
                row.get("error")
                or (
                    f"chunks {[s['id'] for s in row['sources']]} | "
                    f"reference hit {row['reference_hit']}"
                ),
                flush=True,
            )
    # A targeted run should not pay for unrelated worksheet controls.
    report["context_control"] = (
        context_control(pipeline)
        if case_indices is None and dataset != "minerva"
        else []
    )
    report["finished"] = datetime.now(UTC).isoformat()
    save()
    s = report["summary"]
    print(format_summary(s))
    for name, group in report["by_dataset"].items():
        print(
            f"{name} | RAG wins {group['rag_wins']} | ties {group['ties']} "
            f"| losses {group['rag_losses']} | reference coverage "
            f"{group['reference_hits']}/{group['answerable_retrieved']}"
        )
    if s["hc_sections_expected"]:
        print(
            f"HC sections retrieved {s['hc_sections_found']}/"
            f"{s['hc_sections_expected']}"
        )
    if report["context_control"]:
        matched = [x.get("matched") for x in report["context_control"]]
        print(f"Substituted context {matched}")
    incomplete = any("error" in item for item in report["context_control"])
    for row in report["cases"]:
        if "error" in row or "error" in row.get("gold_context", {}):
            incomplete = True
        for name, result in row.get("judges", {}).items():
            if "error" in result:
                print(row["id"], name, result["error"])
                incomplete = True
    if incomplete:
        raise SystemExit(f"Run incomplete. Check errors in {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset",
        choices=("all", *CASE_SETS),
        default="all",
        help="Select the questions to grade. Retrieval always searches both sources.",
    )
    parser.add_argument(
        "--cases",
        nargs="+",
        metavar="INDEX",
        help=(
            "1-based case numbers, e.g. --dataset textbook --cases 1 3. "
            'For all, use --cases \'{"textbook":[1,3],"minerva":[2]}\' '
            "or --cases '[[1,3],[2]]' (textbook first, guide second)."
        ),
    )
    parser.add_argument(
        "--strategy", choices=STRATEGIES, default=DEFAULT_STRATEGY
    )
    parser.add_argument(
        "--judge-model", help="Defaults to JUDGE_MODEL or the answer model."
    )
    args = parser.parse_args()
    case_indices = None
    if args.cases is not None:
        try:
            case_indices = parse_case_indices(args.dataset, args.cases)
        except ValueError as exc:
            parser.error(f"--cases: {exc}")
    with closing(Pipeline()) as pipeline:
        run(
            pipeline,
            args.strategy,
            args.judge_model or os.getenv("JUDGE_MODEL", ANSWER_MODEL),
            args.dataset,
            case_indices=case_indices,
        )


if __name__ == "__main__":
    main()
