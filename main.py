from config import DB_PATH, MODEL_NAME
from db_utils import connect_db, add_columns
from model_utils import load_model
from process_acts import process_acts
from process_judgements import process_judgements

def main():
    conn, cursor = connect_db(DB_PATH)

    add_columns(cursor, conn)

    tokenizer, model, device = load_model(MODEL_NAME)

    process_acts(cursor, conn, tokenizer, model, device)
    process_judgements(cursor, conn, tokenizer, model, device)

    conn.close()


if __name__ == "__main__":
    main()