from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

def addition(*number):
    if not number:
        return 0
    new = sum(number)
    return f"This is your result:{new}"

def multiplication(*number):
    if not number:
        return 0
    numb = 1
    for i in number:
        numb = i * numb
    return f"This is your result:{numb}"

def devision(*number):
    if not number:
        return 0
    checks = number[0]
    for i in number[1:]:
        if  i == 0:
            return "you can not divided by zero"
        checks = checks / i
    return f"your result is:{checks:.2f}"
            
def subtraction(*number):
    if not number:
        return 0
    neww = number[0]
    for i in number[1:]:
        neww = neww - i 

    return f"This is your result:{neww}"



def calculate(operator,*number):
    if operator == "+":
        return addition(*number)
    elif operator == "-":
        return subtraction(*number)
    elif operator == "/":
        return devision(*number)
    elif operator == "*":
        return multiplication(*number)
    else:
        return "invalid operator"
    


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Saud's Real Desk Calculator</title>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
            body {
                min-height: 100vh;
                background: radial-gradient(circle at center, #1e293b 0%, #090d16 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 20px;
            }
            .calculator-body {
                width: 540px;
                background: linear-gradient(145deg, #2b323c, #1a1f26);
                border-radius: 36px;
                padding: 34px;
                box-shadow:
                    0 35px 70px rgba(0, 0, 0, 0.8),
                    inset 0 2px 4px rgba(255, 255, 255, 0.15),
                    0 0 0 5px #11151c;
            }
            .brand-bar {
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 22px;
                padding: 0 8px;
            }
            .brand-name {
                color: #cbd5e1;
                font-weight: 800;
                letter-spacing: 2.5px;
                font-size: 18px;
            }
            .solar-panel {
                width: 130px;
                height: 30px;
                background: #2c241d;
                border-radius: 6px;
                border: 2px solid #111;
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 2px;
                padding: 2px;
            }
            .solar-cell { background: #4a3b2c; border-radius: 2px; }

            /* Realistic LCD Screen */
            .lcd-bezel {
                background: #11151c;
                padding: 12px;
                border-radius: 20px;
                margin-bottom: 28px;
                box-shadow: inset 0 4px 12px rgba(0,0,0,0.85);
            }
            .lcd-screen {
                background: linear-gradient(180deg, #b8c9b4 0%, #9eb39a 100%);
                border-radius: 12px;
                padding: 20px 22px;
                text-align: right;
                box-shadow: inset 0 3px 8px rgba(0,0,0,0.35);
                border: 2px solid #7c8f78;
            }
            #nums {
                width: 100%;
                background: transparent;
                border: none;
                outline: none;
                color: #2d3b2a;
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 26px;
                font-weight: 700;
                text-align: right;
                margin-bottom: 8px;
            }
            #nums::placeholder { color: #5b6e57; font-weight: 400; }
            #output {
                font-family: 'Consolas', 'Courier New', monospace;
                font-size: 52px;
                font-weight: 800;
                color: #141c13;
                min-height: 58px;
                overflow-x: auto;
            }

            /* 3D Tactile Keypad */
            .keypad {
                display: grid;
                grid-template-columns: repeat(4, 1fr);
                gap: 16px;
            }
            button {
                height: 80px;
                border: none;
                border-radius: 18px;
                font-size: 28px;
                font-weight: 700;
                cursor: pointer;
                color: #f8fafc;
                background: linear-gradient(180deg, #3c4552, #2b323d);
                box-shadow: 0 7px 0 #151920, 0 12px 18px rgba(0,0,0,0.45);
                transition: transform 0.06s ease, box-shadow 0.06s ease;
            }
            button:active {
                transform: translateY(6px);
                box-shadow: 0 1px 0 #151920, 0 3px 6px rgba(0,0,0,0.4);
            }
            .btn-ac {
                background: linear-gradient(180deg, #ef4444, #b91c1c);
                box-shadow: 0 7px 0 #7f1d1d, 0 12px 18px rgba(0,0,0,0.45);
                font-size: 22px;
            }
            .btn-del {
                background: linear-gradient(180deg, #64748b, #475569);
                box-shadow: 0 7px 0 #1e293b, 0 12px 18px rgba(0,0,0,0.45);
                font-size: 22px;
            }
            .btn-space {
                background: linear-gradient(180deg, #0ea5e9, #0284c7);
                box-shadow: 0 7px 0 #075985, 0 12px 18px rgba(0,0,0,0.45);
                font-size: 17px;
            }
            .btn-op {
                background: linear-gradient(180deg, #f59e0b, #d97706);
                box-shadow: 0 7px 0 #92400e, 0 12px 18px rgba(0,0,0,0.45);
                font-size: 32px;
            }
            .btn-op.active-op {
                outline: 4px solid #fef08a;
                background: linear-gradient(180deg, #fbbf24, #b45309);
            }
            .btn-eq {
                background: linear-gradient(180deg, #10b981, #059669);
                box-shadow: 0 7px 0 #065f46, 0 12px 18px rgba(0,0,0,0.45);
                font-size: 32px;
            }
        </style>
    </head>
    <body>
        <div class="calculator-body">
            <div class="brand-bar">
                <span class="brand-name">SAUD FX-8000 PRO</span>
                <div class="solar-panel">
                    <div class="solar-cell"></div><div class="solar-cell"></div>
                    <div class="solar-cell"></div><div class="solar-cell"></div>
                </div>
            </div>

            <div class="lcd-bezel">
                <div class="lcd-screen">
                    <input type="text" id="nums" placeholder="e.g. 50 + 30">
                    <div id="output">0</div>
                </div>
            </div>

            <div class="keypad">
                <button class="btn-ac" onclick="clearAll()">AC</button>
                <button class="btn-del" onclick="backspace()">DEL</button>
                <button class="btn-space" onclick="addChar(' ')">NEXT #</button>
                <button class="btn-op" onclick="selectOp('/', '÷', this)">÷</button>

                <button onclick="addChar('7')">7</button>
                <button onclick="addChar('8')">8</button>
                <button onclick="addChar('9')">9</button>
                <button class="btn-op" onclick="selectOp('*', '×', this)">×</button>

                <button onclick="addChar('4')">4</button>
                <button onclick="addChar('5')">5</button>
                <button onclick="addChar('6')">6</button>
                <button class="btn-op" onclick="selectOp('-', '-', this)">−</button>

                <button onclick="addChar('1')">1</button>
                <button onclick="addChar('2')">2</button>
                <button onclick="addChar('3')">3</button>
                <button class="btn-op" onclick="selectOp('+', '+', this)">+</button>

                <button onclick="addChar('0')" style="grid-column: span 2;">0</button>
                <button onclick="addChar('.')">.</button>
                <button class="btn-eq" onclick="runNow()">=</button>
            </div>
        </div>

        <script>
            const inputEl = document.getElementById("nums");
            const outputEl = document.getElementById("output");
            let currentOp = "+";

            function addChar(ch) {
                inputEl.value += ch;
                inputEl.focus();
            }

            function clearAll() {
                inputEl.value = "";
                outputEl.innerText = "0";
                currentOp = "+";
                document.querySelectorAll(".btn-op").forEach(b => b.classList.remove("active-op"));
            }

            function backspace() {
                inputEl.value = inputEl.value.trimEnd().slice(0, -1);
            }

            function selectOp(op, displaySymbol, btnEl) {
                currentOp = op;
                document.querySelectorAll(".btn-op").forEach(b => b.classList.remove("active-op"));
                if (btnEl) btnEl.classList.add("active-op");

                const val = inputEl.value.trim();
                if (val !== "") {
                    inputEl.value = `${val} ${displaySymbol} `;
                }
                inputEl.focus();
            }

            async function runNow() {
                const rawText = inputEl.value.trim();
                if (!rawText) return;

                // Extract operator if typed on keyboard (e.g. 50 + 30)
                if (rawText.includes("+")) currentOp = "+";
                else if (rawText.includes("-")) currentOp = "-";
                else if (rawText.includes("×") || rawText.includes("*")) currentOp = "*";
                else if (rawText.includes("÷") || rawText.includes("/")) currentOp = "/";

                // Extract only clean numbers separated by spaces for FastAPI backend
                const cleanNumbers = rawText.replace(/[+\-×*÷/]/g, " ").trim().split(/\s+/).join(" ");

                const url = `/calc?operator=${encodeURIComponent(currentOp)}&numbers=${encodeURIComponent(cleanNumbers)}`;
                const res = await fetch(url);
                const data = await res.json();

                if (data.error) {
                    outputEl.innerText = "ERR";
                    return;
                }
                outputEl.innerText = String(data.result).replace("This is your result:", "");
            }

            inputEl.addEventListener("keydown", (e) => {
                if (e.key === "Enter") runNow();
            });
        </script>
    </body>
    </html>
    """


@app.get("/calc")
def run_calc(operator:str,numbers:str):
    try:
        modified = [float(x) for x in numbers.split()]
        ans = calculate(operator,*modified)
        return {"result":ans}
    except ValueError:
        return{"error":"Please enter numbers only"}