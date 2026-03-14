from pathlib import Path

path = Path(__file__).parent / 'app.py'
text = path.read_text(encoding='utf8')
marker = "if __name__ == '__main__':"
if marker not in text:
    raise SystemExit('marker not found')

insert = """

@app.route('/api/checkins', methods=['GET'])
def api_checkins():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    c.execute('''
        SELECT id, victim_id, data, timestamp
        FROM checkins
        ORDER BY timestamp DESC
        LIMIT 50
    ''')

    rows = c.fetchall()
    conn.close()

    checkins = [
        {
            \"id\": r[0],
            \"victim_id\": r[1],
            \"data\": json.loads(r[2]) if r[2] else {},
            \"timestamp\": r[3]
        }
        for r in rows
    ]

    return jsonify({\"checkins\": checkins})
"""

new_text = text.replace(marker, insert + "\n" + marker)
path.write_text(new_text, encoding='utf8')
print('inserted api_checkins endpoint')
