from config import BATCH_SIZE_JUDGEMENTS
from embedding_utils import get_batch_embeddings

def process_judgements(cursor, conn, tokenizer, model, device):
    print("JUDGEMENTS STARTED")

    processed = 0

    while True:
        cursor.execute("""
        SELECT unique_id, full_text
        FROM judgements
        WHERE embedding_new IS NULL
        LIMIT ?
        """, (BATCH_SIZE_JUDGEMENTS,))

        rows = cursor.fetchall()

        if not rows:
            print("All judgements processed")
            break

        print(f"\nBatch fetched: {len(rows)}")

        ids = []
        texts = []

        for r in rows:
            ids.append(r[0])
            texts.append(str(r[1]))

        embeddings = get_batch_embeddings(texts, tokenizer, model, device)

        update_data = []
        for i in range(len(ids)):
            update_data.append((
                embeddings[i].tobytes(),
                "inlegalbert",
                ids[i]
            ))

        cursor.executemany("""
        UPDATE judgements
        SET embedding_new=?, embedding_model_name=?
        WHERE unique_id=?
        """, update_data)

        conn.commit()

        processed += len(ids)
        print(f"Processed: {processed}")

    print("JUDGEMENTS DONE")