# Distribution package: contains the project files only (no runtime).
# The tool itself runs on Windows – download it from the Releases page.
FROM scratch
LABEL org.opencontainers.image.source="https://github.com/Rheinwolf/steam-idle-automation"
LABEL org.opencontainers.image.description="Steam Idle Automation – project files (Windows tool, Python + Tkinter)"
LABEL org.opencontainers.image.licenses="MIT"
COPY . /steam-idle-automation
