from flask import Flask, request, render_template, redirect, url_for
app = Flask(__name__)
events = []
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form.get('title')
        date = request.form.get('date')
        if title and date:
            events.append({
                "title": title,
                "date": date
            })
        return redirect(url_for('index'))
    return render_template('index.html', events=events)
@app.route('/delete/<int:event_id>')
def delete(event_id):
    if 0 <= event_id < len(events):
        events.pop(event_id)
    return redirect(url_for('index'))
if __name__ == '__main__':
    app.run(debug=True)