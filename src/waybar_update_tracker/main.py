#!/usr/bin/env python

import subprocess
import json
import sys

# --- Configuration ---
UPDATES_ICON = "󱍷"
NO_UPDATES_ICON = "👍"
ERROR_ICON = "⚠"
# Use absolute path for checkupdates
CHECKUPDATES_CMD = "/usr/bin/checkupdates"
# ---------------------

def get_updates():
    """
    Runs the 'checkupdates' command and captures its output.
    """
    try:
        process = subprocess.run(
            [CHECKUPDATES_CMD],
            capture_output=True,
            text=True,
            timeout=10  # Don't hang forever
        )
        
        if process.returncode == 0:
            return process.stdout, None
        else:
            # checkupdates returns non-zero for other issues (e.g., dbs locked)
            # and prints to stderr
            return None, process.stderr.strip() or "checkupdates error"

    except FileNotFoundError:
        return None, "checkupdates not found. Is pacman-contrib installed?"
    except subprocess.TimeoutExpired:
        return None, "Update check timed out."
    except Exception as e:
        return None, str(e)

def main():
    """
    Main entry point for the waybar-update-tracker script.
    """
    output_data = {
        "text": "",
        "alt": ""  # We use "alt" for the tooltip workaround
    }

    updates_list, error = get_updates()

    if error:
        output_data["text"] = f"Update Error {ERROR_ICON}"
        output_data["alt"] = error
    elif updates_list:
        # Updates are available
        updates = updates_list.strip().split('\n')
        num_updates = len(updates)
        
        output_data["text"] = f"{num_updates} {UPDATES_ICON}"
        
        # Format the package list for the tooltip
        tooltip_packages = "\n".join(updates)
        output_data["alt"] = f"<b>{num_updates} Package Updates:</b>\n{tooltip_packages}"
    else:
        # No updates
        output_data["text"] = f"Up to date {NO_UPDATES_ICON}"
        output_data["alt"] = "System is up to date"

    try:
        # Print the valid, single-line JSON
        print(json.dumps(output_data))
    except Exception as e:
        # Fallback in case of a very strange error
        print(json.dumps({"text": f"Script Error {ERROR_ICON}", "alt": str(e)}))
        sys.exit(1)

if __name__ == "__main__":
    main()
