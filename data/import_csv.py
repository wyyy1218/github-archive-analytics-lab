"""
Import GH Archive CSV files into github_archive_db.
Run from project root: python data/import_csv.py
Requires tables created via data_sql/init.sql first.
"""
import os
import numpy as np
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

DATA_DIR = os.path.dirname(os.path.abspath(__file__))

IMPORT_TASKS = [
    ("users.csv", "users", ["user_id"]),
    ("repositories.csv", "repositories", ["repo_id"]),
    ("users_detail.csv", "users_detail", ["user_id"]),
    ("repositories_detail.csv", "repositories_detail", ["repo_id"]),
    ("events.csv", "events", ["event_id"]),
    ("user_follows.csv", "user_follows", ["follower_login", "followee_login"]),
    ("repo_contributors.csv", "repo_contributors", ["repo_id", "user_id"]),
    ("pull_requests.csv", "pull_requests", ["github_pr_id"]),
    ("repo_branches.csv", "repo_branches", ["commit_sha"]),
    ("repo_topics.csv", "repo_topics", ["repo_id", "topic_name"]),
    ("stargazers.csv", "stargazers", ["event_id"]),
]


def _load_env():
    root = os.path.dirname(DATA_DIR)
    for path in (
        os.path.join(root, "backend", ".env"),
        os.path.join(root, ".env"),
    ):
        if os.path.isfile(path):
            load_dotenv(path)
            break


def _build_engine():
    url = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://root@localhost:3306/github_archive_db?charset=utf8mb4",
    )
    return create_engine(url)


def smart_import():
    engine = _build_engine()

    with engine.connect() as conn:
        conn.execute(text("SET FOREIGN_KEY_CHECKS = 0;"))
        conn.commit()

        for file_name, table_name, pk_cols in IMPORT_TASKS:
            path = os.path.join(DATA_DIR, file_name)
            if not os.path.exists(path):
                print(f"Skip {file_name}: file not found")
                continue

            print(f"Importing {table_name}...")

            df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
            df = df.replace({True: 1, False: 0})
            df = df.replace({np.nan: None})

            date_cols = [c for c in df.columns if "at" in c or "starred" in c]
            for col in date_cols:
                df[col] = (
                    pd.to_datetime(df[col], errors="coerce", utc=True)
                    .dt.strftime("%Y-%m-%d %H:%M:%S")
                )
                df[col] = df[col].replace({"NaT": None, np.nan: None})

            if table_name == "repositories_detail":
                repos = pd.read_sql(
                    "SELECT repo_id, full_name FROM repositories", conn
                )
                if "full_name" in df.columns:
                    df = df.drop(columns=["full_name"])
                df = pd.merge(df, repos, on="repo_id", how="inner")

            df = df.drop_duplicates().drop_duplicates(subset=pk_cols, keep="first")

            db_cols = pd.read_sql(f"SELECT * FROM {table_name} LIMIT 0", conn).columns
            valid_cols = [c for c in df.columns if c in db_cols]
            df = df[valid_cols]

            data_list = df.to_dict(orient="records")
            if not data_list:
                print(f"  {table_name}: no rows to insert")
                continue

            cols_str = ", ".join([f"`{c}`" for c in valid_cols])
            placeholders = ", ".join([f":{c}" for c in valid_cols])
            sql = text(
                f"INSERT IGNORE INTO {table_name} ({cols_str}) VALUES ({placeholders})"
            )

            try:
                chunk_size = 500
                for i in range(0, len(data_list), chunk_size):
                    conn.execute(sql, data_list[i : i + chunk_size])
                conn.commit()
                print(f"  {table_name}: {len(data_list)} rows")
            except Exception as e:
                print(f"  {table_name} failed: {e}")

        conn.execute(text("SET FOREIGN_KEY_CHECKS = 1;"))
        conn.commit()
        print("Import finished.")


if __name__ == "__main__":
    _load_env()
    smart_import()
