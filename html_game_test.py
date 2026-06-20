import asyncio
import json
import websockets

html_content = """<!DOCTYPE html>
<html>
<head>
    <title>Live Simulation</title>
</head>
<body style="background: #fff; margin: 0; overflow: hidden;">
    <canvas id="simCanvas" width="1000" height="600"></canvas>
    <script>
        const canvas = document.getElementById('simCanvas');
        const ctx = canvas.getContext('2d');
        const ws = new WebSocket('ws://localhost:8765');
        ws.onmessage = (event) => {
            const data = json = JSON.parse(event.data);
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = '#000';
            ctx.beginPath();
            ctx.arc(data.x, data.y, 20, 0, Math.PI * 2);
            ctx.fill();
        };
    </script>
</body>
</html>
"""

async def handler(websocket):
    x, y = 100, 300
    speed = 4
    try:
        while True:
            x += speed
            if x > 800:
                x = 0
            await websocket.send(json.dumps({"x": x, "y": y}))
            await asyncio.sleep(1 / 60)
    except websockets.exceptions.ConnectionClosed:
        pass

async def main():
    with open("index.html", "w") as f:
        f.write(html_content)
    async with websockets.serve(handler, "localhost", 8765):
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())

