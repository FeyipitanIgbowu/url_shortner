class URLRepository:
    def __init__(self, db):
        self.db = db

    def save_url(self, original_url, short_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO urls (original_url, short_id) VALUES (?, ?)',
            (original_url, short_id)
        )
        url_id = cursor.lastrowid
        conn.commit()
        cursor.close()
        conn.close()
        return url_id

    def find_by_short_id(self, short_id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM urls WHERE short_id = ?', (short_id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return dict(row) if row else None

    def find_by_original_url(self, original_url):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM urls WHERE original_url = ?', (original_url,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return dict(row) if row else None
