from flask import Flask, render_template, jsonify, request
import threading
import asyncio
import os
from spam_bot import bot_instance, MESSAGE_FILE, load_dotenv

app = Flask(__name__)

# Background thread runner
def run_bot_loop():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(bot_instance.start())

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/status')
def get_status():
    total_groups = sum(len(groups) for groups in bot_instance.target_groups_by_folder.values())
    return jsonify({
        'status': bot_instance.status,
        'isRunning': bot_instance.is_running,
        'cycleCount': bot_instance.cycle_count,
        'totalGroups': total_groups,
        'totalSuccess': bot_instance.total_success,
        'totalFail': bot_instance.total_fail,
        'lastRun': bot_instance.last_run_time,
        'nextRun': bot_instance.next_run_time,
        'interval': int(os.getenv('INTERVAL_MINUTES', 60)),
        'logs': bot_instance.logs[-50:] # Send last 50 logs
    })

@app.route('/api/start', methods=['POST'])
def start_bot():
    if not bot_instance.is_running:
        bot_thread = threading.Thread(target=run_bot_loop)
        bot_thread.daemon = True
        bot_thread.start()
        return jsonify({'success': True, 'message': 'Bot started'})
    return jsonify({'success': False, 'message': 'Bot already running'})

@app.route('/api/stop', methods=['POST'])
def stop_bot():
    if bot_instance.is_running:
        bot_instance.stop()
        return jsonify({'success': True, 'message': 'Stopping bot...'})
    return jsonify({'success': False, 'message': 'Bot not running'})

@app.route('/api/message', methods=['GET', 'POST'])
def handle_message():
    if request.method == 'POST':
        content = request.json.get('content')
        with open(MESSAGE_FILE, 'w', encoding='utf-8') as f:
            f.write(content)
        # Update global message in bot
        import spam_bot
        spam_bot.MESSAGE = content
        return jsonify({'success': True})
    else:
        try:
            with open(MESSAGE_FILE, 'r', encoding='utf-8') as f:
                content = f.read()
        except:
            content = ""
        return jsonify({'content': content})

@app.route('/api/config', methods=['POST'])
def update_config():
    data = request.json
    interval = data.get('interval')
    
    # Update .env file
    lines = []
    with open('.env', 'r') as f:
        lines = f.readlines()
    
    with open('.env', 'w') as f:
        for line in lines:
            if line.startswith('INTERVAL_MINUTES='):
                f.write(f'INTERVAL_MINUTES={interval}\n')
            else:
                f.write(line)
    
    # Update runtime config
    import spam_bot
    spam_bot.INTERVAL_MINUTES = int(interval)
    os.environ['INTERVAL_MINUTES'] = str(interval)
    
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
