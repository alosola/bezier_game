# Bezier Studio

A small interactive browser app for exploring Bezier curves with De Casteljau's algorithm.

## Run

```bash
uv run bezier
```

Open the URL printed in the terminal (normally `http://localhost:8000`) in your browser. Click the canvas to add 2 to 10 control points, then press **Go** to trace the curve with De Casteljau's construction. Drag placed points to reshape the curve, or move the `t` slider to inspect a specific interpolation step. **Reset Curve** starts over.

If port 8000 is already in use, choose another one:

```bash
PORT=8001 uv run bezier
```
