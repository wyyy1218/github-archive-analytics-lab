"""
One-off script to backfill missing avatar URLs and PR states in github_archive_db.
"""
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

_backend_dir = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(_backend_dir, ".env"))

DB_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root@localhost:3306/github_archive_db?charset=utf8mb4",
)


def enrich_data():
    engine = create_engine(DB_URL)
    with engine.connect() as conn:
        print("Backfilling data...")

        sql_users = """
        UPDATE users
        SET avatar_url = CONCAT('https://github.com/', login, '.png')
        WHERE avatar_url IS NULL OR avatar_url = 'None';
        """
        res1 = conn.execute(text(sql_users))
        print(f"  users avatar_url: {res1.rowcount} rows updated")

        sql_contributors = """
        UPDATE repo_contributors rc
        JOIN users u ON rc.user_id = u.user_id
        SET rc.avatar_url = u.avatar_url
        WHERE rc.avatar_url IS NULL OR rc.avatar_url = 'None';
        """
        res2 = conn.execute(text(sql_contributors))
        print(f"  repo_contributors avatar_url: {res2.rowcount} rows updated")

        sql_pr_state = """
        UPDATE pull_requests
        SET state = 'closed'
        WHERE state IS NULL;
        """
        conn.execute(text(sql_pr_state))

        conn.commit()
        print("Done.")


if __name__ == "__main__":
    enrich_data()
