def build_context(results):

    chunks = []

    for result in results:

        chunks.append(
            result["document"]
        )

    return "\n\n".join(chunks)