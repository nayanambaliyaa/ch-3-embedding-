from config import BATCH_SIZE_ACTS
from tqdm import tqdm

def process_acts(cursor, conn, tokenizer, model, device):
    processed = 0

    while True:
        cursor.execute("""
        SELECT act_id, sr_no, act_title
        FROM acts
        WHERE embedding IS NULL
        LIMIT ?
        """, (BATCH_SIZE_ACTS,))

        rows = cursor.fetchall()

        if not rows:
            break

        print(f"\nProcessing ACTS batch: {len(rows)}")

        for row in tqdm(rows, desc="ACTS Embedding", leave=False):
            act_id, sr_no, text = row

            emb = get_chunked_embedding(str(text), tokenizer, model, device)

            if emb is None:
                continue

            cursor.execute("""
            UPDATE acts
            SET embedding=?, embedding_model_name=?
            WHERE act_id=? AND sr_no=?
            """, (
                emb.tobytes(),
                "inlegalbert",
                act_id,
                sr_no
            ))

            processed += 1

        conn.commit()
        print(f"ACTS processed: {processed}")

    print("ACTS DONE")