# Steam Idle Automation without a window, together with a Steam client (v1.5.5).
#
#   docker build -f packaging/server/Dockerfile -t steam-idle-server .
#
# Steam itself is NOT in this image: Debian's "steam-installer" downloads it from Valve at
# the first start, after you agreed in its window. You sign in yourself, once, in the browser
# (noVNC, port 6080). x86-64 only, because Steam is. How to use it: docs/wiki/Command-Line-and-Server.md
FROM debian:trixie-slim

LABEL org.opencontainers.image.source="https://github.com/Rheinwolf/steam-idle-automation"
LABEL org.opencontainers.image.description="Steam Idle Automation – server mode with a Steam client (you sign in through the browser)"
LABEL org.opencontainers.image.licenses="MIT"

RUN dpkg --add-architecture i386 \
 && printf 'deb http://deb.debian.org/debian trixie main contrib non-free\ndeb http://deb.debian.org/debian-security trixie-security main contrib non-free\n' > /etc/apt/sources.list \
 && rm -f /etc/apt/sources.list.d/* \
 && apt-get update -q && DEBIAN_FRONTEND=noninteractive apt-get dist-upgrade -y -q \
 && DEBIAN_FRONTEND=noninteractive apt-get install -y -q --no-install-recommends \
      steam-installer steam-libs steam-libs-i386:i386 libgl1-mesa-dri libgl1-mesa-dri:i386 \
      xvfb openbox x11vnc novnc websockify dbus-x11 zenity fonts-dejavu-core \
      python3 python3-pip python3-qrcodegen tini procps curl ca-certificates \
 # Debian's own cryptography (websockify brings it along) is too old for the messenger, HPKE came with 47;
 # pip cannot remove it, so the new one goes to /usr/local, which Python looks at first
 && python3 -m pip install -q --ignore-installed --no-cache-dir --break-system-packages 'cryptography>=47' \
 && DEBIAN_FRONTEND=noninteractive apt-get purge -y -q --auto-remove python3-pip \
 && rm -rf /var/lib/apt/lists/*

COPY src /opt/steam-idle-automation/src
COPY languages /opt/steam-idle-automation/languages
COPY VERSION LICENSE /opt/steam-idle-automation/
COPY packaging/server/entrypoint.sh packaging/server/steam-idle /usr/local/bin/
RUN chmod 755 /usr/local/bin/entrypoint.sh /usr/local/bin/steam-idle \
 && useradd -m -u 1000 steam && python3 -m compileall -q /opt/steam-idle-automation/src

USER steam
ENV HOME=/home/steam LANG=C.UTF-8 DISPLAY=:1 GSK_RENDERER=cairo LIBGL_ALWAYS_SOFTWARE=1
VOLUME /home/steam
EXPOSE 6080 8765
HEALTHCHECK --interval=2m --timeout=30s --start-period=2m CMD steam-idle status --json >/dev/null || exit 1
ENTRYPOINT ["tini", "--", "entrypoint.sh"]
