"""Shared helpers. Repositories receive an open connection and never commit."""
import oracledb


class BaseRepository:
    def __init__(self, conn: oracledb.Connection):
        self.conn = conn

    def _all(self, sql: str, params: dict | None = None) -> list[dict]:
        with self.conn.cursor() as cur:
            cur.execute(sql, params or {})
            cols = [c[0].lower() for c in cur.description]
            return [dict(zip(cols, row)) for row in cur.fetchall()]

    def _one(self, sql: str, params: dict | None = None) -> dict | None:
        rows = self._all(sql, params)
        return rows[0] if rows else None

    def _scalar(self, sql: str, params: dict | None = None):
        with self.conn.cursor() as cur:
            cur.execute(sql, params or {})
            row = cur.fetchone()
            return row[0] if row else None

    def _execute(self, sql: str, params: dict | None = None) -> int:
        """Run INSERT/UPDATE/DELETE and return the number of rows touched."""
        with self.conn.cursor() as cur:
            cur.execute(sql, params or {})
            return cur.rowcount

    def _insert_returning(self, sql: str, params: dict, id_col: str) -> int:
        with self.conn.cursor() as cur:
            new_id = cur.var(int)
            cur.execute(f"{sql} RETURNING {id_col} INTO :new_id", {**params, "new_id": new_id})
            return int(new_id.getvalue()[0])
