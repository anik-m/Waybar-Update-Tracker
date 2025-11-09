# Waybar Pacman Update Module
A simple, installable Python module to check for pacman updates and display them in Waybar, made for pacman.

## Requirements
1. pacman-contrib: Required for the checking updates script.

```bash
sudo pacman -S pacman-contrib
```

2. pipx: The recommended tool for installing Python applications.
```bash
sudo pacman -S pipx
```

Using pipx is highly recommended as it installs the application and its dependencies in a clean, isolated environment.
## Installation
1. Clone this repository or download the files into a directory. Navigate into the directory:
```bash
cd waybar-pacupdate
```

2. Install the package using pipx:
```bash
pipx install .
```

This will install the script to `~/.local/bin/`. You must ensure this path is in your system's PATH variable for Waybar to find it (and for you to run it).You can add it to your .bashrc or .zshrc if it's not already there:
```bash
export PATH="$HOME/.local/bin:$PATH"
```
## Waybar Configuration
After installing, update your config.jsonc to use the new installed script.

```jsonc

    "custom/pacupdate": {
      // IMPORTANT: Use the absolute path to the NEW installed script
      "exec": "/home/your-username/.local/bin/waybar-pacupdate",
      "return-type": "json",
      "format": "{text}",
      
      //use your preferred terminal
      "on-click": "alacritty -e sudo pacman -Syu",
      
      // 3600s = 1 hour. Recommended over 30s.
      "interval": 3600 
    },
```
