# ART by Codes

**ART by Codes** turns ordinary text into large, colorful FIGlet/ASCII typography directly in your terminal. It supports static gradients, 14 solid colors, 12 gradient themes, and animated moving gradients. It creates terminal text art—not PNG/JPG image files.

## Features

- 12 RGB gradient themes: rainbow, neon, ocean, sunset, forest, fire, ice, synthwave, toxic, cotton-candy, gold, and monochrome.
- 14 solid colors, plus optional bold output.
- Animated gradients with adjustable speed, frame rate, and duration. Press **Ctrl+C** to stop.
- FIGlet font selection and terminal-width control.
- Export plain UTF-8 ASCII art to a .txt file without ANSI color codes.
- Font, theme, and color listing commands.

## Requirements

- Python 3.10 or newer.
- A modern terminal. True-color ANSI support is recommended for color and required for the intended animated appearance.
- pyfiglet (installed from requirements.txt).

## Installation

```bash
git clone https://github.com/albido/Art-by-Codes.git
cd Art-by-Codes
python -m pip install -r requirements.txt
```

## Quick start

```bash
# Render text with the default FIGlet font
python art_by_codes.py "CYBRARY GHOUL"

# Animated rainbow gradient (Ctrl+C stops it)
python art_by_codes.py "ART by Codes" --theme rainbow --animate

# Animated synthwave gradient for 10 seconds
python art_by_codes.py "ART by Codes" --theme synthwave --animate --duration 10

# Solid cyan, bold text
python art_by_codes.py "HELLO" --color cyan --bold

# Choose a font and gradient theme
python art_by_codes.py "HELLO" --font slant --theme ice

# Save plain ASCII art to a text file
python art_by_codes.py "HELLO" --output hello.txt
```

## Themes and colors

```bash
python art_by_codes.py --list-themes
python art_by_codes.py --list-colors
python art_by_codes.py --list-fonts
```

Gradient themes: rainbow, neon, ocean, sunset, forest, fire, ice, synthwave, toxic, cotton-candy, gold, monochrome.

Solid colors: white, red, green, blue, yellow, magenta, cyan, orange, purple, pink, lime, gold, teal, coral.

## Command-line options

| Option | Description |
|---|---|
| --font NAME | FIGlet font (default: standard) |
| --width N | Output width, from 20 to 300 columns |
| --theme NAME | Apply a gradient theme |
| --color NAME | Apply a solid color (mutually exclusive with --theme) |
| --animate | Animate the gradient; stop with Ctrl+C |
| --speed N | Animation speed, from 0.05 to 5 (default: 0.35) |
| --fps N | Frame rate, from 1 to 60 (default: 20) |
| --duration N | Animation duration in seconds; omit for continuous animation |
| --bold | Use bold terminal text |
| --no-color | Disable color output |
| --force-color | Force ANSI colors when output is redirected |
| --output FILE, -o FILE | Save plain ASCII art to a UTF-8 text file |
| --list-fonts | List available FIGlet fonts |
| --list-themes | List gradient themes (does not require pyfiglet) |
| --list-colors | List solid colors (does not require pyfiglet) |
| --help | Show help |

## Compatibility notes

Designed for Windows Terminal, modern PowerShell, Linux terminals, and Termux. Animated mode requires an interactive terminal with ANSI cursor controls and true-color support. Static monochrome output and text export remain available without color support.

## License

MIT. See https://opensource.org/license/mit/.
