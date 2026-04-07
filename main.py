from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Умный Пёс</title>
    <style>
        :root {
            --bg-color: #000000;
            --card-bg: #111111;
            --sber-green: #21ad37;
            --text-main: #ffffff;
            --warning-orange: #ff9500;
        }

        body {
            background-color: var(--bg-color);
            color: var(--text-main);
            font-family: 'YS Text', sans-serif;
            margin: 0;
            padding: 0;
            height: 100vh;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        .container {
            flex: 1;
            padding: 40px 60px;
            display: flex;
            flex-direction: column;
        }

        .header-area {
            margin-bottom: 30px;
        }

        h1 { font-size: 3.5rem; margin: 0; font-weight: bold; }

        .main-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 25px;
            max-width: 1100px;
        }

        .big-button {
            background: var(--card-bg);
            border: 2px solid #222;
            border-radius: 25px;
            padding: 40px;
            cursor: pointer;
            transition: 0.2s;
            display: flex;
            flex-direction: column;
        }

        .big-button:hover {
            border-color: var(--sber-green);
            transform: scale(1.02);
            background: #161616;
        }

        .cmd-name { font-size: 2.2rem; font-weight: bold; margin-bottom: 10px; }
        .cmd-diff { font-size: 1rem; color: var(--sber-green); font-weight: bold; text-transform: uppercase; letter-spacing: 1px; }

        /* ЭКРАН ОБУЧЕНИЯ (ВЫРОВНЕННЫЙ) */
        .training-container {
            display: none; 
            flex-direction: row; 
            gap: 40px;
            align-items: flex-start;
            width: 100%;
        }

        .video-wrapper {
            flex: 1.3; 
            display: flex;
            flex-direction: column;
            gap: 20px;
        }

        .video-display {
            background: #080808;
            border-radius: 40px;
            aspect-ratio: 16/9;
            border: 2px solid #222;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
        }

        .info-wrapper {
            flex: 0.7; 
            display: flex;
            flex-direction: column;
            gap: 20px;
            /* Выравнивание текстового блока по верхнему краю видео (учитывая заголовок слева) */
            margin-top: 85px; 
        }

        .card-panel {
            background: #111;
            padding: 30px;
            border-radius: 30px;
            border-left: 10px solid;
        }

        .tech-panel { border-left-color: var(--sber-green); }
        .error-panel { border-left-color: var(--warning-orange); background: #1a1510; }

        .card-panel h2, .card-panel h3 { margin-top: 0; font-size: 1.8rem; }
        .card-panel h2 { color: var(--sber-green); }
        .card-panel h3 { color: var(--warning-orange); }
        .card-panel p { font-size: 1.2rem; line-height: 1.6; color: #eee; white-space: pre-line; margin: 0; }

        .footer {
            height: 120px;
            background: #0a0a0a;
            border-top: 1px solid #222;
            display: flex;
            align-items: center;
            padding: 0 60px;
        }

        .sber-logo {
            width: 50px;
            height: 50px;
            background: linear-gradient(45deg, #21ad37, #007bff);
            border-radius: 50%;
            margin-right: 30px;
            box-shadow: 0 0 20px rgba(33, 173, 55, 0.4);
        }

        .bubbles { display: flex; gap: 15px; }
        .bubble {
            background: #1a1a1a;
            border: 1px solid #333;
            padding: 12px 25px;
            border-radius: 50px;
            font-size: 1.1rem;
            color: #ccc;
        }

        .back-btn {
            color: #888;
            background: none;
            border: 1px solid #333;
            padding: 10px 20px;
            border-radius: 12px;
            cursor: pointer;
            font-size: 1rem;
            margin-top: 10px;
            width: fit-content;
        }
        .back-btn:hover { color: #fff; border-color: #555; }
    </style>
</head>
<body>

    <div class="container">
        <div id="view-main">
            <div class="header-area">
                <h1>Умный Пёс</h1>
            </div>
            <div class="main-grid">
                <div class="big-button" onclick="openCmd('СИДЕТЬ', 'ЛЕГКО • 5 МИН', '1. Поднесите лакомство к самому носу.\\n2. Плавно ведите руку вверх и за голову.\\n3. Собака сядет сама.\\n4. Похвалите!', 'Если собака пятится назад, проводите тренировку в углу или у стены.')">
                    <span class="cmd-diff">Легко • 5 мин</span>
                    <span class="cmd-name">СИДЕТЬ</span>
                </div>
                <div class="big-button" onclick="openCmd('ЛЕЖАТЬ', 'СРЕДНЕ • 10 МИН', '1. Дайте команду «Сидеть».\\n2. Опустите руку с едой строго вниз.\\n3. Дождитесь касания пола локтями.\\n4. Угостите.', 'Если собака вскакивает, придержите лакомство у земли дольше, не отдавая сразу.')">
                    <span class="cmd-diff">Средне • 10 мин</span>
                    <span class="cmd-name">ЛЕЖАТЬ</span>
                </div>
                <div class="big-button" onclick="openCmd('ДАЙ ЛАПУ', 'ЛЕГКО • 3 МИН', '1. Зажмите еду в кулаке.\\n2. Дождитесь, пока собака тронет руку лапой.\\n3. Сразу откройте ладонь.\\n4. Похвалите.', 'Если собака грызет руку, не открывайте кулак. Ждите именно движения лапой.')">
                    <span class="cmd-diff">Легко • 3 мин</span>
                    <span class="cmd-name">ДАЙ ЛАПУ</span>
                </div>
                <div class="big-button" onclick="openCmd('ЖДИ', 'ПРОФИ • 15 МИН', '1. Усадите собаку — жест «Стоп».\\n2. Сделайте один шаг назад.\\n3. Вернитесь и отдайте еду.\\n4. Увеличивайте время.', 'Если собака сорвалась — верните её на место без еды и начните заново.')">
                    <span class="cmd-diff">Профи • 15 мин</span>
                    <span class="cmd-name">ЖДИ</span>
                </div>
            </div>
        </div>

        <div id="view-info" class="training-container">
            <div class="video-wrapper">
                <div style="display: flex; align-items: center; gap: 20px;">
                    <h1 id="display-name">Команда</h1>
                    <span id="display-diff" style="color: var(--sber-green); font-size: 1.2rem; font-weight: bold; border: 1px solid #333; padding: 5px 15px; border-radius: 10px;"></span>
                </div>
                <div class="video-display">
                    <span style="color: #444; font-size: 1.2rem;">Видео-плеер</span>
                </div>
                <button class="back-btn" onclick="closeCmd()">← Назад к выбору</button>
            </div>

            <div class="info-wrapper">
                <div class="card-panel tech-panel">
                    <h2>Техника обучения</h2>
                    <p id="display-text"></p>
                </div>
                <div class="card-panel error-panel">
                    <h3>Типичные ошибки</h3>
                    <p id="display-error"></p>
                </div>
            </div>
        </div>
    </div>

    <div class="footer">
        <div class="sber-logo"></div>
        <div class="bubbles" id="foot-bubbles">
            <div class="bubble">«Сбер, покажи команду Сидеть»</div>
            <div class="bubble">«Что ты умеешь?»</div>
            <div class="bubble">«Помощь»</div>
        </div>
    </div>

    <script>
        function openCmd(name, diff, text, error) {
            document.getElementById('view-main').style.display = 'none';
            document.getElementById('view-info').style.display = 'flex';
            document.getElementById('display-name').innerText = name;
            document.getElementById('display-diff').innerText = diff;
            document.getElementById('display-text').innerText = text.replace(/\\\\n/g, '\\n');
            document.getElementById('display-error').innerText = error;

            document.getElementById('foot-bubbles').innerHTML = `
                <div class="bubble">«Сбер, назад»</div>
                <div class="bubble">«Выход»</div>
            `;
        }

        function closeCmd() {
            document.getElementById('view-info').style.display = 'none';
            document.getElementById('view-main').style.display = 'block';

            document.getElementById('foot-bubbles').innerHTML = `
                <div class="bubble">«Сбер, покажи команду Сидеть»</div>
                <div class="bubble">«Что ты умеешь?»</div>
                <div class="bubble">«Помощь»</div>
            `;
        }
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


if __name__ == '__main__':
    app.run(debug=True)
