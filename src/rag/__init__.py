"""Interactive question answering and the original five-question demo."""

import argparse
from contextlib import closing

from rag.pipeline import Pipeline


def main(questions=None, verbose=False) -> None:
    with closing(Pipeline()) as pipeline:

        def show(question):
            result = pipeline.ask(question)
            if verbose:
                for source in result["sources"]:
                    location = source["section"] or "Front matter"
                    if source["page_start"]:
                        location = f"p. {source['page_start']}"
                        if source["page_end"] != source["page_start"]:
                            location += f"–{source['page_end']}"
                    print(
                        f"#{source['similarity_rank']} chunk {source['id']} "
                        f"{source['document']} {location} "
                        f"({source['score']:.3f}) {source['text'][:200]}..."
                    )
            print(f"\n\033[32mAssistant (RAG):\033[0m {result['rag_answer']}")
            print(
                f"\n\033[36mAssistant (Without RAG):\033[0m "
                f"{result['plain_answer']}"
            )

        if questions:
            for question in questions:
                show(question)
            return
        while True:
            try:
                question = input("\nYou: ").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if question.lower() in {"quit", "exit"}:
                break
            if question:
                show(question)


def cli(questions=None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "-v",
        "--verbose",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="Show retrieved passages and similarity scores (default: off).",
    )
    args = parser.parse_args()
    main(questions=questions, verbose=args.verbose)


if __name__ == "__main__":
    from rag.cases import TEXTBOOK_CASES

    cli([case.question for case in TEXTBOOK_CASES[:5]])
