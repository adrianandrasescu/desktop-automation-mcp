"""
MCP Server for Windows Desktop Automation via pyautogui.
Gives Claude Code eyes and hands on the Windows desktop.
"""

import base64
import io
import pyautogui
import pygetwindow as gw
from mcp.server.fastmcp import FastMCP

# Safety: don't move mouse to corner (prevents failsafe trigger)
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

mcp = FastMCP("desktop")


@mcp.tool()
def screenshot(region: str | None = None) -> list:
    """Take a screenshot of the entire screen or a region.
    region: optional "x,y,width,height" string
    Returns the image for visual inspection."""
    if region:
        x, y, w, h = [int(v.strip()) for v in region.split(",")]
        img = pyautogui.screenshot(region=(x, y, w, h))
    else:
        img = pyautogui.screenshot()

    buf = io.BytesIO()
    img.save(buf, format="PNG")
    b64 = base64.standard_b64encode(buf.getvalue()).decode()
    return [{"type": "image", "data": b64, "mimeType": "image/png"}]


@mcp.tool()
def click(x: int, y: int, button: str = "left", clicks: int = 1) -> str:
    """Click at screen coordinates.
    button: 'left', 'right', or 'middle'
    clicks: number of clicks (2 for double-click)"""
    pyautogui.click(x, y, clicks=clicks, button=button)
    return f"Clicked {button} at ({x}, {y}) x{clicks}"


@mcp.tool()
def move_to(x: int, y: int) -> str:
    """Move the mouse cursor to screen coordinates."""
    pyautogui.moveTo(x, y)
    return f"Moved to ({x}, {y})"


@mcp.tool()
def type_text(text: str, interval: float = 0.02) -> str:
    """Type text using the keyboard.
    interval: seconds between keystrokes"""
    pyautogui.typewrite(text, interval=interval)
    return f"Typed {len(text)} characters"


@mcp.tool()
def hotkey(*keys: str) -> str:
    """Press a keyboard shortcut. Examples: hotkey('ctrl','c') or hotkey('alt','f4')"""
    pyautogui.hotkey(*keys)
    return f"Pressed {'+'.join(keys)}"


@mcp.tool()
def press_key(key: str, presses: int = 1) -> str:
    """Press a single key. Examples: 'enter', 'tab', 'escape', 'space', 'backspace'"""
    pyautogui.press(key, presses=presses)
    return f"Pressed {key} x{presses}"


@mcp.tool()
def scroll(clicks: int, x: int | None = None, y: int | None = None) -> str:
    """Scroll the mouse wheel. Positive = up, negative = down.
    Optionally at specific coordinates."""
    pyautogui.scroll(clicks, x=x, y=y)
    direction = "up" if clicks > 0 else "down"
    return f"Scrolled {direction} {abs(clicks)} clicks"


@mcp.tool()
def get_mouse_position() -> str:
    """Get current mouse cursor position."""
    pos = pyautogui.position()
    return f"Mouse at ({pos.x}, {pos.y})"


@mcp.tool()
def get_screen_size() -> str:
    """Get screen resolution."""
    size = pyautogui.size()
    return f"Screen size: {size.width}x{size.height}"


@mcp.tool()
def list_windows(title_filter: str = "") -> str:
    """List all visible windows, optionally filtered by title substring."""
    windows = gw.getAllWindows()
    results = []
    for w in windows:
        if not w.title:
            continue
        if title_filter and title_filter.lower() not in w.title.lower():
            continue
        results.append(f"  [{w.left},{w.top} {w.width}x{w.height}] {w.title}")
    return f"Windows ({len(results)}):\n" + "\n".join(results) if results else "No windows found"


@mcp.tool()
def focus_window(title: str) -> str:
    """Bring a window to the foreground by title (partial match)."""
    windows = gw.getWindowsWithTitle(title)
    if not windows:
        return f"No window found matching '{title}'"
    win = windows[0]
    try:
        win.activate()
        return f"Focused: {win.title}"
    except Exception as e:
        # Sometimes needs minimize/restore to actually focus
        try:
            win.minimize()
            win.restore()
            return f"Focused (via restore): {win.title}"
        except Exception:
            return f"Failed to focus '{win.title}': {e}"


@mcp.tool()
def drag(start_x: int, start_y: int, end_x: int, end_y: int, duration: float = 0.5) -> str:
    """Drag from one point to another."""
    pyautogui.moveTo(start_x, start_y)
    pyautogui.drag(end_x - start_x, end_y - start_y, duration=duration)
    return f"Dragged ({start_x},{start_y}) -> ({end_x},{end_y})"


if __name__ == "__main__":
    mcp.run(transport="stdio")
