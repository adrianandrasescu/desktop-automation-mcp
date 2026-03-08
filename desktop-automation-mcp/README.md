# Desktop Automation MCP Server

MCP (Model Context Protocol) server that gives Claude Code eyes and hands on the Windows desktop via pyautogui.

## Requirements

- Python 3.10+
- Windows (uses pyautogui + pygetwindow for Windows-specific window management)

```
pip install pyautogui pygetwindow mcp Pillow
```

## Setup

Add to `~/.claude/settings.json`:

```json
{
  "mcpServers": {
    "desktop": {
      "command": "python",
      "args": ["C:/mcp/desktop-automation/server.py"],
      "disabled": false
    }
  }
}
```

Restart Claude Code to load the MCP server.

## Tools

### Vision
| Tool | Description |
|------|-------------|
| `screenshot(region?)` | Capture full screen or a region (`"x,y,width,height"`). Returns image. |
| `get_screen_size()` | Get screen resolution. |

### Mouse
| Tool | Description |
|------|-------------|
| `click(x, y, button?, clicks?)` | Click at coordinates. `button`: left/right/middle. `clicks`: 2 for double-click. |
| `move_to(x, y)` | Move cursor to coordinates. |
| `drag(start_x, start_y, end_x, end_y, duration?)` | Drag from one point to another. |
| `scroll(clicks, x?, y?)` | Scroll wheel. Positive = up, negative = down. |
| `get_mouse_position()` | Get current cursor position. |

### Keyboard
| Tool | Description |
|------|-------------|
| `type_text(text, interval?)` | Type text character by character. |
| `hotkey(*keys)` | Press a shortcut, e.g. `hotkey('ctrl', 'c')`. |
| `press_key(key, presses?)` | Press a single key: `enter`, `tab`, `escape`, etc. |

### Window Management
| Tool | Description |
|------|-------------|
| `list_windows(title_filter?)` | List visible windows with position/size. Optional title filter. |
| `focus_window(title)` | Bring a window to foreground by partial title match. |

## Safety

- `pyautogui.FAILSAFE = True` — move mouse to top-left corner to abort
- `pyautogui.PAUSE = 0.1` — small delay between actions to prevent runaway clicks

## Typical workflow

1. `screenshot()` — see the current screen
2. `list_windows()` — find the target window
3. `focus_window("Docker")` — bring it to front
4. `screenshot()` — confirm it's visible
5. `click(x, y)` — click the button you need
