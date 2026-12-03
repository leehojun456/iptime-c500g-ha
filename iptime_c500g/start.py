import ipaddress
import json
import os
import re
import socket
from pathlib import Path
from urllib.parse import quote

OPTIONS_PATH = Path("/data/options.json")
CONFIG_PATH = Path("/tmp/iptime-c500g.json")


def build_config(options):
    host = options["camera_host"].strip()
    password = options["camera_password"]
    if not password:
        raise ValueError("Set camera_password to the RTSP password from the ipTIME CCTV app.")

    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        label = r"[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
        if len(host) > 253 or not re.fullmatch(rf"{label}(?:\.{label})*\.?", host):
            raise ValueError("Set camera_host to the camera IP address or DNS name.") from None
    else:
        if address.version == 6:
            if address.scope_id:
                raise ValueError("Use an IPv6 address without an interface scope.")
            host = f"[{address}]"

    relay_port = options.get("relay_port", 18554)
    if type(relay_port) is not int or not 1024 <= relay_port <= 65535:
        raise ValueError("Set relay_port to an integer between 1024 and 65535.")

    source = f"rtsp://admin:{quote(password, safe='')}@{host}:554/onvif1"
    return {
        "app": {"modules": ["streams", "rtsp"]},
        "log": {"level": "info", "streams": "error", "rtsp": "error"},
        "streams": {"c500g": source},
        "rtsp": {"listen": f"0.0.0.0:{relay_port}"},
    }


def main():
    try:
        options = json.loads(OPTIONS_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        raise SystemExit(
            "Check the app configuration. Enter the camera IP/DNS name and its RTSP password, "
            "then save and restart the app."
        ) from None

    try:
        config = build_config(options)
    except ValueError as error:
        raise SystemExit(str(error)) from None
    except (KeyError, TypeError, AttributeError):
        raise SystemExit("Enter the camera IP/DNS name and RTSP password.") from None

    os.umask(0o077)
    CONFIG_PATH.write_text(json.dumps(config), encoding="utf-8")
    relay_port = options.get("relay_port", 18554)
    app_hostname = socket.gethostname().replace("_", "-")
    print(f"Home Assistant Stream Source URL: rtsp://{app_hostname}:{relay_port}/c500g")
    os.execv("/usr/local/bin/go2rtc", ["go2rtc", "-config", str(CONFIG_PATH)])


if __name__ == "__main__":
    main()
